"""world.execute(me);  Motion score in 130 BPM, drawing units at 1920 x 1080.
Every frame is a pure function of the audio clock. Local coordinates have their
origin at the optical centre. Marks are paths, including the lettering."""
from pathlib import Path
from functools import lru_cache
from contextlib import contextmanager
from math import *
import sys, os
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.renderlib'))
import skia as sk
import numpy as np
K=0x14141A
W=0xF7F4E8
R=0xFC3926
G=0x7E9563
Y=0xFFB52E
V=0x8256C7
H=0xFFBAA7
B=60/130
START=.218
FPS=60
N=12741
def cut(n):return round((START+n*B)*FPS)
bounds=[0,32,63,95,127,159,191,223,239,255,287,319.25,351,383,415.5,464]
cuts=[0]+[cut(x) for x in bounds[1:-1]]+[N]
def clamp(v,l=0,h=1):return max(l,min(h,v))
def mix(a,b,u):return a+(b-a)*u
def ramp(a,b,x):return clamp((x-a)/(b-a))
def sm(a,b,x):
    u=ramp(a,b,x)
    return u*u*(3-2*u)
def out(a,b,x):return 1-(1-ramp(a,b,x))**4
def expin(a,b,x):return ramp(a,b,x)**4
def rgb(x,y,u):
    return sum(round(mix((x>>i)&255,(y>>i)&255,clamp(u)))<<i for i in [0,8,16])
def pol(r,a):return r*cos(a),r*sin(a)
def series(n):return np.arange(n)*tau/n
def proj(x,y,z,a,d,r=1750):
    x,z=x*cos(a)+z*sin(a),z*cos(a)-x*sin(a)
    y,z=y*cos(d)-z*sin(d),z*cos(d)+y*sin(d)
    p=r/np.maximum(70,r+z)
    return np.column_stack((x*p,y*p)),z
def coord(x,y):return np.column_stack((x,y)).tolist()
def rng(seed=0):return np.random.default_rng(seed)
@contextmanager
def tr(x=0,y=0,r=0,s=1,sy=None):
    C.save()
    C.translate(x,y)
    if r:C.rotate(r)
    C.scale(s,s if sy==None else sy)
    try:yield
    finally:C.restore()
@lru_cache(2048)
def ink(col,w=0,alpha=1):
    p=sk.Paint(AntiAlias=True,Color=(round(clamp(alpha)*255)<<24)|col)
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(max(.05,w))
        p.setStrokeJoin(sk.Paint.kRound_Join)
        p.setStrokeCap(sk.Paint.kRound_Cap)
    return p
def bg(k=W):C.clear(0xff000000|k)
def box(x,y,w,h,k=K,st=0,o=1):
    if w>0 and h>0:C.drawRect(sk.Rect.MakeXYWH(x,y,w,h),ink(k,st,o))
def disc(x,y,r,k=K,st=0,o=1):
    if r>0:C.drawCircle(x,y,r,ink(k,st,o))
def oval(x,y,rx,ry,k=K,st=0,o=1):
    if rx>0 and ry>0:C.drawOval(sk.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),ink(k,st,o))
def line(x,y,u,v,k=K,w=2,o=1):C.drawLine(x,y,u,v,ink(k,w,o))
def path(p,k=K,w=0,o=1):C.drawPath(p,ink(k,w,o))
def poly(p,k=K,w=0,o=1,closed=None):
    if len(p)>1:path(sk.Path.Polygon(list(map(tuple,p)),not w if closed is None else closed),k,w,o)
def stroke(x,y,k=K,w=2,o=1,closed=False):poly(coord(x,y),k,w,o,closed)
def dots(p,k=K,w=4,o=1):
    if len(p):C.drawPoints(sk.Canvas.kPoints_PointMode,list(map(tuple,p)),ink(k,w,o))
def seg(p,k=K,w=2,o=1):
    if len(p):C.drawPoints(sk.Canvas.kLines_PointMode,list(map(tuple,p)),ink(k,w,o))
def clip(x,y,w,h):C.clipRect(sk.Rect.MakeXYWH(x,y,w,h))
def clipdisc(x,y,r):C.clipPath(sk.Path.Circle(x,y,r),doAntiAlias=True)
def arc(x,y,r,a,d,k,w=3,o=1):
    if r>0:C.drawArc(sk.Rect.MakeLTRB(x-r,y-r,x+r,y+r),a,d,False,ink(k,w,o))
def cross(x,y,d=10,k=K,w=2,o=1):
    line(x-d,y,x+d,y,k,w,o);line(x,y-d,x,y+d,k,w,o)
def ticks(x,y,r,n=96,k=K,rot=0,size=18,w=1.8,o=1):
    a=series(n)+rot
    rr=np.repeat(np.where(np.arange(n)%4==0,r+size*1.7,r+size*.58),2)
    rr[::2]=r
    a=np.repeat(a,2)
    seg(coord(x+rr*np.cos(a),y+rr*np.sin(a)),k,w,o)
def hatch(x,y,w,h,k=K,angle=35,step=12,lw=2,o=1):
    with tr(x,y,angle):
        a=np.arange(-w,w+1,step)
        seg(coord(a.repeat(2),np.tile([-h,h],len(a))),k,lw,o)
def star(x,y,r,k=K,n=10,inside=.22,rot=0):
    a=series(n*2)+rot
    rr=np.where(np.arange(2*n)%2==0,r,r*inside)
    poly(coord(x+rr*np.cos(a),y+rr*np.sin(a)),k)
def cursor(x,y,r=22,col=R,rail=True):
    if rail:
        disc(x,y,r+9+4*pulse,col,1.8)
        disc(x,y,r+15+14*pulse,col,1,.34)
    disc(x,y,r,col)
def guides(col=K,opa=.43):
    for x in (-892,892):
        for y in (-478,478):cross(x,y,11,col,1.6,opa)
def polartext(s,r,a,delta,h=23,k=K,f='m'):
    for i,c in enumerate(s):
        if c==' ':continue
        with tr(0,0,a+(i-(len(s)-1)/2)*delta):
            txt(c,0,-r,h,k,f)
def grid(space=100,k=K,o=.16,x=0,y=0,extent=1180):
    a=np.arange(-extent,extent+1,space)
    for j in a:
        line(-extent,j+y,extent,j+y,k,1,o)
        line(j+x,-extent,j+x,extent,k,1,o)
FONT={'m':'consolab','l':'consola','a':'ariblk','s':'timesi','b':'BOD_BI',
      'd':'HATTEN','g':'GOTHICB','p':'BOD_R','f':'impact','t':'times','c':'CascadiaMono','i':'arialbi'}
@lru_cache(None)
def face(f):
    t=sk.Typeface.MakeFromFile(os.path.join(os.environ['WINDIR'],'Fonts',FONT[f]+'.ttf'))
    if t is None:t=sk.Typeface.MakeFromFile('C:/Windows/Fonts/arialbd.ttf')
    fn=sk.Font(t,256)
    fn.setLinearMetrics(True)
    fn.setHinting(sk.FontHinting.kNone)
    return fn
@lru_cache(1600)
def letters(s,f,tracking):
    font=face(f)
    gl=font.textToGlyphs(s)
    widths=font.getWidths(gl)
    p=sk.Path();advance=0
    for g,wd in zip(font.getPaths(gl),widths):
        if g:p.addPath(g,advance,0)
        advance+=wd+tracking
    r=p.computeTightBounds()
    return p,r
def txt(s,x,y,h,k=K,f='m',width=0,st=0,o=1,align=0,tracking=0,maxw=0):
    if not s or h<.2 or o<=0:return
    p,r=letters(str(s),f,tracking)
    dy=h/max(.1,r.height())
    dx=width/max(.1,r.width()) if width else dy
    if maxw and dx*r.width()>maxw:dx=maxw/r.width()
    C.save()
    C.translate(x-align*r.width()*dx/2,y)
    C.scale(dx,dy)
    C.translate(-r.centerX(),-r.centerY())
    path(p,k,st/dy,o)
    C.restore()
def word(s,x,y,w,h,u,col=K,f='d',delay=.085,rot=0):
    # Individually weighted type, vertical rise on each attack
    for i,c in enumerate(s):
        if c==' ':continue
        q=out(0,.92,u-delay*i)
        if q<=0:continue
        unit=w/(len(s)-.48*s.count('I'))
        gap=.52 if c=='I' else 1
        dx=unit*(i-.48*s[:i].count('I')+gap*.5)-w*.5
        with tr(x+dx,y+(1-q)*h*.55,rot*(1-q)):
            txt(c,0,0,h*q,col,f,unit*.9*gap)
def wipe(a,b,v,k=K,x=0,y=0):
    if v>a:disc(x,y,1800*expin(a,b,v),k)
def beam(q,col=R,ang=0):
    if 0<q<1:
        with tr(0,0,ang):
            box(-1160,-850+1700*sm(0,.74,q),2320,1700*sm(.27,1,q)-1700*sm(0,.74,q),col)
def orbit(x,y,r,t,k=K):
    disc(x,y,r,k,1.6)
    ticks(x,y,r+8,80,k,t*.2,12)
    arc(x,y,r-11,t*65,74,R,4)
    arc(x,y,r-11,t*65+130,31,k,4)
    for i in range(6):
        dx,dy=pol(r,t*.24+i*tau/6)
        disc(x+dx,y+dy,6,k)
def formula(s,x,y,h=30,col=K):txt(s,x,y,h,col,'s')
def tag(s,x,y,h=20,col=K,align=0):
    txt(s,x,y,h,col,'m',align=align,tracking=16)
def rings(x,y,v,col=K,count=10,r=800):
    for j in range(count):
        u=(j+v)%count/count
        disc(x,y,r*u**1.45,col,1+3*u,sm(1,.7,u))
def flight(u,r,fn,N=360):
    th=np.linspace(0,clamp(u)*tau,N)
    return fn(th*r)
# Tone layer: fine grain on stock, very faint optical falloff around the lens.
@lru_cache(3)
def stock(w,h):
    y,x=np.ogrid[-1:1:h*1j,-1:1:w*1j]
    n=rng(4).normal(0,1,(h,w))
    data=np.zeros((h,w,4),np.uint8)
    data[:,:,:3]=np.where(n[:,:,None]>1.15,255,4)
    data[:,:,3]=np.clip((x*x+y*y)**2*2.05+2+np.abs(n)*1.65,0,19).astype(np.uint8)
    data[:,:,:3]=np.where(n[:,:,None]>1.15,data[:,:,3:4],0)
    return sk.Image.fromarray(data,colorType=sk.ColorType.kBGRA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
DATA=ROOT/'work/v1/bands.npy'
def prep_audio():
    DATA.parent.mkdir(parents=True,exist_ok=True)
    import subprocess as sp
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(ROOT/'music.flac'),'-ac','1','-ar','24000','-f','f32le','-'])
    data=np.frombuffer(raw,dtype=np.float32)
    clips=np.lib.stride_tricks.sliding_window_view(np.pad(data,800),1600)[::400][:N]
    bands=[]
    for part in np.array_split(clips,32):
        ft=abs(np.fft.rfft(part*np.hanning(1600)))**2
        edges=[1,9,22,90,210,480,750]
        bands.append(np.column_stack([np.sqrt(ft[:,l:r].sum(1)) for l,r in zip(edges,edges[1:])]))
    z=np.concatenate(bands)
    z=np.minimum(z/np.percentile(z,98,axis=0),1.3)
    np.save(DATA,np.stack([np.convolve(c,[.08,.22,.4,.22,.08],'same') for c in z.T],1))
def render(surface,i,texture=True):
    global C,T,b,pulse,hit,hi,voice,sound
    if 'sound' not in globals():
        if not DATA.is_file():prep_audio()
        sound=np.load(DATA)
    T=i/FPS;b=(T-START)/B
    hit,_,voice,_,hi,_=sound[i]
    pulse=exp(-5*(b%1))*.8+.2*hit
    C=surface.getCanvas()
    C.save()
    w,h=surface.width(),surface.height()
    C.scale(w/1920,h/1080);C.translate(960,540)
    bg()
    j=sum(i>=x for x in cuts)-1
    # A cut is rounded to the nearest frame. Never modulo a negative pickup
    # in the incoming reel, even if the discrepancy is below half a frame.
    local=b-bounds[j] if j==0 else max(0.,b-bounds[j])
    with tr():scenes[j](local)
    C.restore()
    if texture:C.drawImage(stock(w,h),0,0)


# I / the contact closes, a body is instantiated and the simulation starts
def socket(x,y,k):
    with tr(x,y):
        box(-106,-78,212,156,W)
        box(-106,-78,212,156,k,6)
        for i in [-1,1]:
            box(-55*i-13,-37,26,74,k)
            for j in [-1,1]:disc(i*89,j*60,4,k)
def power(v):
    u=max(0,v+.47)
    if v<7.5:
        q=out(0,2.5,u)
        h=sm(2.25,3.25,u)
        d=-270-680*(1-q)+322*h
        guides()
        # a heavy cord with a travelling surge
        xs=np.linspace(-1120,d-98,160)
        ys=np.sin((xs-d+98)*.013)*84*np.sin(np.pi*(xs-d+98)/1300)*(.62+.38*cos(u*2))*(1-h)
        stroke(xs,ys,K,18)
        stroke(xs,ys-2,W,2,.65)
        socket(290,0,K)
        with tr(d,0):
            for i in [-1,1]:
                box(25,i*43-10,154,20,R if h<.98 else K)
                disc(151,i*43,5,W)
            box(-110,-85,149,170,K)
            for i in range(5):box(-170+15*i,-39,8,78,K)
            with tr(-30,0,18):
                poly([(-5,-48),(20,-48),(4,-8),(26,-8),(-17,48),(-4,7),(-27,7)],W)
        if u<3.28:
            word('POWER',-465,-270,846,221,u*1.6,K,'d')
            tag('I  /  O',290,171,26)
            line(466,0,1020,0,K,7)
            for i in range(6):
                x=500+80*i
                cross(x,-68,7,K,1)
            txt('01',860,370,150,R,'b',align=1)
            tag('M I L I',-875,434,24,K,-1)
        else:
            disc(182,0,1250*out(3.28,5.1,u),R)
            with tr(0,0,0,out(3.3,4.45,u)):
                for i in range(10):
                    r=210+i*47+30*pulse
                    arc(0,0,r,27*v+i*16,265,K,2)
                ticks(0,0,298,120,K,v*.22,32,3)
                disc(0,0,268,K)
                txt('ON',0,-6,165,W,'a',width=427)
                polartext('P R O T E C T I O N',383,10*(u-5),6.5,38,W)
                polartext('P R O T E C T I O N',383,180+10*(u-5),6.5,38,W)
            wipe(6.96,7.98,u,W)
    elif v<15.5:
        q=v-7.5
        guides()
        # orthographic exploded assembly
        with tr(-355,0,-12+11*sm(1,4,q),1+expin(6.9,8,q)*2):
            for j in range(5):
                t=out(.22*j,2.7+.25*j,q)
                y=(j-2)*(72+51*(1-sm(3,4.2,q)))+(-1050 if j%2==0 else 1050)*(1-t)
                with tr(0,y):
                    X=[(-380,0),(-12,-142),(380,0),(12,142)]
                    poly([(x,y+26) for x,y in X],K)
                    poly(X,[W,K,W,R,W][j]);poly(X,K,4,1,True)
                    if j%2==0:
                        oval(0,0,128,50,K)
                        oval(0,0,84,32,W)
                        for a in (-283,283):oval(a,0,14,6,K)
                    else:
                        oval(0,0,141,46,W,3)
                        oval(0,0,172,58,W,2)
                line(-286,y-74,-286,y+56,K,1.6)
                line(286,y-74,286,y+56,K,1.6)
            cursor(0,-270-270*(1-out(3.6,5,q)),39)
        with tr(0,0,0,1-expin(6.9,8,q)):
            tag('new Object( )',175,-301,26,R,-1)
            word('OBJECT',510,-122,702,206,q*1.7)
            word('CREATION',510,111,702,206,(q-2.48)*1.7)
            line(168,287,862,287,K,2)
            for j in range(5):disc(186+48*j,347,12,R if q>=j*.7 else K)
            txt('{  }',823,349,59,K,'m')
        wipe(6.87,8,q,K,-355,0)
    elif v<23.5:
        bg(K);q=v-15.5
        guides(W)
        z=sm(4.1,5.4,q)
        for i in range(17):
            x=(i-8)*103
            h=40+240*(.55+.4*sin(i*.82+4*q))*(1-z)+30*hit
            for d in (-1,1):
                y=d*(72+h+80*z)
                line(x,0,x,y,W,1,.4)
                box(x-32,y-12,64,24,R if i%4==1 else W)
                tag('%02X'%int((abs(y)*i)%256),x,y+d*48,18,W)
        box(-950,-67-88*z,1900,134+176*z,K)
        if q<4.05:
            txt('me = ('+str(int(q*79)).zfill(3)+', '+str(int(hit*120)).zfill(3)+', '+str(int(hi*180)).zfill(3)+')',0,0,76,W,'m')
        else:word('INITIALIZATION',0,0,1754,219,(q-4.04)*2,W,'d',.054)
        wipe(6.98,8,q,W)
    else:
        q=v-23.5
        guides()
        u=out(0,2.9,q)
        with tr(0,0,11*q,1.05+expin(7,8.5,q)*1.7):
            for j in range(-9,10):
                f=j/9
                oval(0,365*f,365*sqrt(max(0,1-f*f))*u,24*(1-f*f),K,2,.8)
            for j in range(14):
                oval(0,0,366*abs(sin(j*pi/14+q*.24))*u,365,K,1.8)
            ticks(0,0,394,120,K,q*.14,20)
            cursor(*pol(404,-q*.42),24)
        if q<4.05:
            tag('x',-590,0,39);tag('y',590,0,39)
            line(-860,0,-633,0,K,2);line(633,0,860,0,K,2)
        else:
            box(-980,-164,1960,328,W)
            word('SIMULATION',0,0,1780,268,(q-4.05)*1.5,K,'d',.055)
            wipe(7.36,8.5,q,K,632,0)
def knot(a,rad,t,kind=0):
    if kind==0:
        r=rad*(.68+.31*np.cos(3*a+t*.09))
        return r*np.cos(2*a),r*np.sin(2*a),rad*.44*np.sin(3*a+t*.09)
    return rad*np.cos(3*a+t*.1),rad*np.cos(2*a),rad*.54*np.sin(5*a)
def wire(v,rad=405,k=W,accent=R,kind=0,n=146,thick=77,shift=0):
    # Swept torus knot with a moving normal frame. Back sections are drawn first.
    a=series(n)+shift
    p=np.stack(knot(a,rad,v,kind),1)
    d=np.roll(p,-1,0)-np.roll(p,1,0)
    d/=np.linalg.norm(d,axis=1)[:,None]
    n1=np.cross(d,[0,0,1])
    n1/=np.linalg.norm(n1,axis=1)[:,None]
    n2=np.cross(d,n1)
    q=series(30)
    ring=p[:,None,:]+thick*(np.cos(q)[None,:,None]*n1[:,None,:]+np.sin(q)[None,:,None]*n2[:,None,:])
    pts,z=proj(*ring.reshape(-1,3).T,v*.194,v*.105+.3)
    pts=pts.reshape(n,-1,2)
    z=z.reshape(n,-1).mean(1)
    for j in np.argsort(-z):
        t=(j/n-v*.08)%1
        col=accent if t<.14 else k
        poly(pts[j].tolist(),col,2.3+1.1*(t<.14),clamp(.86-z[j]/950,.22,1),True)
    loc,_=proj(*knot(np.array([v*.08*tau+shift]),rad,v,kind),v*.194,v*.105+.3)
    cursor(*loc[0],24+9*pulse,accent)
def overture(v):
    bg(K)
    if v<7.98:
        # Title over an accelerated perspective flight
        for j in range(17):
            t=((j+v*1.86)/17)%1
            r=55+1270*t**3
            with tr(0,0,v*3+t*44):
                box(-r,-r*.68,2*r,1.36*r,R if j%5==2 else W,2+3*t,t*.93)
                for x in [-r,r]:
                    for y in [-.68*r,.68*r]:disc(x,y,t*7,W)
        disc(0,0,115*out(0,1,v),R)
        with tr(0,0,0,.88+.12*out(0,1.1,v)+.03*pulse+.14*expin(6,8,v)):
            box(-826,-120,1652,240,K)
            txt('world.execute(me);',0,0,159,W,'m',1500)
            tag('M  I  L  I',0,-198,31,W)
        wipe(7.1,8,v,W)
    elif v<15.98:
        bg()
        with tr(0,0,-14):
            grid(91,K,.135,(v*60)%91,(v*140)%91,1500)
        p=np.linspace(-1,1,17)
        x,y,z=[d.flatten() for d in np.meshgrid(p,p,np.linspace(-1,1,7))]
        u=sm(8,14,v)
        dz=(v-8)*.21
        zz=((z+dz+1)%2-1)*780
        amp=90+70*hit
        pt,ds=proj(580*x,580*y+amp*np.sin(5*x+3*z+2*v),zz,.3*v,v*.09,1210)
        for j in range(9):
            pp=pt[(ds>=-1250+j*260)&(ds<-990+j*260)]
            dots(pp.tolist(),K if j!=3 else R,3+25*(1-j/9)**3,.94)
        cursor(0,0,60+hit*40)
        wipe(14.74,16,v,K)
    elif v<24:
        with tr(0,0,0,1+1.8*expin(22,24,v)):
            for i in range(3):
                ticks(0,0,508+55*i,128,W,v*.1+i,14,2,.45)
            wire(v-13,453,W,R,n=200,thick=68+hit*39)
        guides(W)
    else:
        u=sm(26.8,31,v)
        with tr(0,0,v*3-50,1-.95*u):
            a=np.linspace(-1.7,1.7,191)
            for j in range(46):
                d=(j+v*2)%46/46
                x=890*np.cos(pi*a*.7+d*3+v*.33)
                y=(d-.5)*635+237*np.sin(pi*a*1.14+v*.78)+80*np.sin(x*.012+v)
                stroke(x,y,R if .42<d<.58 else W,2.6,.89)
        cursor(0,0,18+8*pulse)
        wipe(29.98,31,v,W)
def axes(k=K,y=0):
    line(-1070,y,1070,y,k,1.6,.5)
    line(0,-660,0,660,k,1.6,.5)
    for x in range(-900,901,75):
        line(x,y-6,x,y+6,k,2,.7)
def mathverse(v):
    guides()
    if v<8:
        p=np.arange(-3,4)
        x,y,z=[i.flatten() for i in np.meshgrid(p,p,p)]
        a=out(.4,2.26,v);h=out(2.44,4.38,v);j=out(4.5,6.6,v)
        with tr(-250*a,0,-v*2):
            pts,d=proj(x*103*a,y*103*h,z*103*j,j*(v-3)*.38,j*.44)
            dots(pts.tolist(),K,17+20*(1-a))
            cursor(*pts[276],21+6*pulse)
            if j>.02:
                for i in [0,6]:
                    for l in [0,6]:
                        for dim in range(3):
                            ix=[i,l];ix.insert(dim,slice(None))
                            poly(pts.reshape(7,7,7,2)[tuple(ix)].tolist(),K,1.6,j)
        num=int(v>.53)+int(v>2.6)+int(v>4.64)
        txt(str(num),576,-47,296,K,'b')
        tag('DIMENSION',580,195,30,R)
        line(344,134,815,134,K,2)
        wipe(7.3,8,v,K)
    elif v<16:
        bg(K)
        q=v-8
        u=sm(3.55,7.6,q)
        # Preserve arc length at every step as the circle unrolls
        a=np.linspace(-pi,pi,421)
        k=max(.00001,1-u)
        x=np.sin(a*k)*276/k
        y=276*((1-np.cos(a*k))/k-k)
        for j in (1,-1):
            stroke(x,y+j*24,W,1.2,.39,False)
        for j in range(0,421,7):
            dx,dy=pol(16,a[j]*k+pi/2)
            line(x[j]-dx,y[j]-dy,x[j]+dx,y[j]+dy,W,2.4)
        n=int(out(0,2.5,q)*420)+1
        stroke(x[:n],y[:n],W,7)
        idx=int((1-u)*(n-1)+u*210)
        cursor(x[idx],y[idx],26)
        if q<3.61:
            ticks(0,0,312,112,W,q*.3,21)
            txt('r',82,-53,68,W,'s')
            line(0,0,275,0,R,3)
            disc(0,0,6,R)
            polartext('CIRCUMFERENCE',397,15*q,8,44,W)
        else:
            txt('2πr',0,385-96*u,103,W,'s')
    elif v<24:
        bg(K)
        q=v-16
        axes(W)
        xx=np.linspace(-1110,1110,500)
        amp=182*out(0,2.05,q)
        fn=lambda x:amp*np.sin(x/143-q*.85)
        for j in range(13):
            stroke(xx,fn(xx+j*9)-j*8,W,1.5,.37-j*.025)
        stroke(xx,fn(xx),W,7)
        x=-620+1240*sm(.1,7.8,q)
        y=fn(x)
        slope=amp/143*cos(x/143-q*.85)
        with tr(x,y,degrees(atan(slope))):
            l=420*out(2.49,4,q)
            line(-l,0,l,0,R,5)
            if l>200:
                txt('dy / dx',-l*.63,-43,38,R,'s')
            cursor(0,-28,28)
        txt('sin x',-827,367,90,W,'s',align=-1)
        if q>4:tag('TANGENT',807,-404,29,W,1)
        wipe(6.97,8,q,W)
    else:
        q=v-24;z=sm(3.8,7.85,q)
        a=np.linspace(-pi,pi,481)
        with tr(0,0,-10*(1-z)):
            for i in range(24):
                j=(i+q*2)%24/24
                r=143+535*j+34*hit
                stroke(r*np.sin(a),r*np.sin(a)*np.cos(a)*1.13*(1-z),R if i%7==0 else K,2.7,sm(0,.14,j)*sm(1,.88,j))
            cursor(0,0,21+60*z)
        txt('lim',-733,-338,105,K,'s')
        tag('x  ->  +inf',-730,-240,20)
        word('LIMIT',640,350,420,120,(q-3.3)*1.75)
scenes=[power,overture,mathverse]

# II / switch. First triplet changes a physical quantity, second changes a symbol.
def gaze(v,openeye):
    w=480
    h=225*openeye
    p=sk.Path().moveTo(-w,0).cubicTo(-w*.48,-h*1.53,w*.5,-h*1.53,w,0).cubicTo(w*.52,h*1.53,-w*.53,h*1.53,-w,0).close()
    path(p,W)
    with tr():
        C.clipPath(p,doAntiAlias=True)
        x=118*sin(v*2.1)
        disc(x,0,193,R)
        ticks(x,0,98,112,K,v,62,2)
        disc(x,0,78+21*hit,K)
        disc(x-43,-44,25,W)
    path(p,K,10)
    for j in range(17):
        x=(j/16-.5)*820
        y=-(1-(x/w)**2)*h*1.12
        line(x,y,x*1.05,y-29-16*cos(x/327),K,6)
def switch(v):
    if v<8:
        u=sm(4.95,5.68,v)
        a=np.linspace(-1120,1120,450)
        grid(100,K,.18,0,0,1100)
        with tr(0,0,-9*(1-sm(1.2,2,v))):
            axes()
            for d in range(8):
                y=196*(1-u)*np.sin(a*.013-2*v+d*.12)-110*u
                stroke(a,y+d*8,K,8 if not d else 1.6,1-d*.09)
            x=-840+v*210
            cursor(x,196*(1-u)*sin(x*.013-2*v)-110*u,24)
        if v<2.85:
            word('SWITCH',0,-334,1016,151,v*1.8,K)
            tag('i(t)',-738,373,53,R)
        else:
            txt('AC',-625,-352,171,K if u<.6 else R,'a',st=0 if u<.6 else 3)
            txt('DC',625,329,171,K if u>.6 else R,'a',st=0 if u>.6 else 3)
            if v>5.41:
                line(-960,135,960,135,R,4)
                for j in range(-11,12):
                    disc(j*95+(v*90)%95,135,8,R)
        wipe(7,8,v,R)
    elif v<16:
        q=v-8
        bg(R)
        with tr(0,0,v*10,1.1):
            for j in range(16):
                a=np.linspace(0,2.85*pi,144)
                r=65+a*116
                th=j*pi/8+a*.79+v*.31
                pp=coord(r*np.cos(th),r*np.sin(th))+coord(r*np.cos(th+.153),r*np.sin(th+.153))[::-1]
                poly(pp,K)
        with tr(0,0,11*sin(v),1+expin(6.62,8,q)*3):
            disc(0,0,374,W)
            disc(0,0,367,K,2)
            gaze(v,1-.96*exp(-((q-1.95)/.37)**2)-.95*exp(-((q-5.12)/.24)**2))
        for i in range(2):
            if q>3.35:
                polartext('D I Z Z Y',440,q*24+180*i,12,91,W,'f')
        wipe(7.27,8,q,K)
    elif v<24:
        bg(K)
        q=v-16
        d=1-2*sm(4.68,5.54,q)
        for j in range(3):
            rad=[341,442,603][j]
            ticks(0,0,rad,120+j*28,W,v*.16*(-1)**j,37,2)
            disc(0,0,rad,W,1.5)
        for i in range(12):
            with tr(0,0,i*30-12*v):
                txt(str(i or 12),0,-295,33,W,'p')
        with tr(0,0,180*sin(v*.69)):
            poly([(-10,34),(0,-423),(10,34)],R)
            poly([(-30,40),(0,210),(30,40)],W)
        disc(0,0,205,K)
        txt('A.D.' if d>0 else 'B.C.',0,0,130*max(.04,abs(d)),W,'b',width=384)
        for sign in [-1,1]:
            with tr(730*sign,0,90*sign):
                word('TIME',0,0,633,141,q+1,W,'d')
                line(-393,115,393,115,R,6)
    else:
        bg(K)
        q=v-24
        for z in [-1,1]:
            x=z*486*(1-sm(.8,6.78,q))
            a=series(184)
            for j in range(33):
                r=296+69*np.sin(5*a+z*q*.68+j*.124)+j*3
                stroke(x+r*np.cos(a),r*np.sin(a),R if z==1 else W,2,.88,True)
            disc(x,0,30+14*pulse,R if z==1 else W)
        wipe(7,8,q,W)
def rosette(v,base,pen,mark,mode=0):
    # Three moving guilloche fields with independently rotating phases
    a=np.linspace(0,tau,440)
    for j in range(30):
        h=v*.38+j*.056
        r=427+(88+37*hit)*np.sin((7+mode)*a+h)+47*np.cos(3*a-v*.28)+j*5.6
        ang=a+v*.06+j*.006
        stroke(r*np.cos(ang),r*np.sin(ang),mark if j%13<4 else pen,2,.94)
    for i in range(12):
        with tr(0,0,30*i-v*7.5):
            w=44+25*sin(v*.72)
            oval(0,-454,w,258,pen,2.2)
            disc(0,-685,10,mark)
    disc(0,0,294,base)
    ticks(0,0,298,132,pen,v*.1,17,2)
    for i in range(8):
        cursor(*pol(322,pi*i*.25+v*.19),9+9*hit,mark,False)
def chorus(v,last=False):
    base,pen,mark=(R,K,W) if last else (W,K,R)
    bg(base)
    q=v%8;sec=int(v/8)
    if q<3.95 and sec<2:
        word1='IF' if not sec else 'THEN'
        # folded kaleidoscope bleeding off the top and bottom
        with tr(0,0,v*4,1.12-.16*out(.3,1.8,q)+.056*pulse):
            rosette(v,base,pen,mark,sec)
        d=1 if q<2 else -1
        with tr(0,0,0,1+.32*exp(-6*(q%2))):
            txt(word1,0,-98,113,pen,'a',width=238 if not sec else 399)
            txt('I CAN',0,64,128,pen,'d',width=372)
            star(0,199,43,mark,8,.28,v)
        for s in [-1,1]:
            with tr(800*s,0,d*90):
                txt('if ( )' if sec==0 else '{   }',0,0,89,pen,'m')
    elif sec<2:
        u=q-3.95
        bg(pen)
        for j in range(24):
            d=j/24
            a=np.linspace(-1,1,171)
            y=316+118*np.cos(5*a+v*.56+4*d)+d*145
            for z in [-1,1]:stroke(1050*a,y*z,mark if j%8<2 else base,2.75,1)
        box(-1000,-156,2000,312,pen)
        if not last and sec==0:
            # separate the two inserted letters from the existing glyphs
            phase=sm(.05,1.53,u)
            for i,c in enumerate('STIMULATIONS'):
                add=i in (1,11)
                j=i-(1 if i>=1 else 0)
                x=mix((j-4.5)*153,(i-5.5)*148,phase)
                y=(1-phase)*(410 if i==1 else -410) if add else 0
                txt(c,x,y,250,mark if add else base,'d',width=131,o=phase if add else 1)
        else:
            word('EXECUTION' if last else 'SATISFACTION',0,0,1740,267,u*1.66,base,'d',.037)
    elif sec==2:
        with tr(-410,0,0,.86+.13*out(0,1.8,q)+.065*pulse):
            ticks(0,0,369,120,pen,v*.23,32,3)
            for j in range(24):
                with tr(0,0,j*15+v*6):
                    box(-4,-338,8,53,mark if j%3==0 else pen)
            disc(0,0,265,pen)
            if q<4:
                if last:
                    txt('?',0,0,360,base,'b')
                else:
                    for x in (-82,82):oval(x,-59,24,45,base)
                    arc(0,0,150,24,132,base,20)
            else:
                with tr(0,0,120*out(4,5.6,q)):
                    poly([(177,0),(-82,151),(-82,-151)],mark)
        if q<4:
            if last:
                for j in range(15):
                    with tr():
                        clip(0,-126+j*17,1050,17)
                        e=sm(.92+j*.08,3.55,q)
                        txt('you',420+e*(820+296*sin(j*23)),-2,239,pen,'b',o=1-e)
            else:txt('you',420,-2,239,pen,'b')
            line(116,181,773,181,pen,2)
            cursor(787,181,25,mark)
        else:
            word('EXECUTE',441,-30,856,243,(q-4)*1.7,pen)
            tag('world.execute( me )',440,174,29,pen)
    else:
        bg(K)
        for z in [-1,1]:
            for j in range(14):
                with tr(0,0,(2*j+q*6)*z):
                    oval(0,0,827-26*j,143+8*j,base if z>0 else mark,2,.85)
        d=sm(.1,5,q)
        for j in range(11):
            r=(932-j*31)*(1-d)+226+9*j
            disc(0,0,r,base,2)
        disc(0,0,214,K)
        txt('WE',0,-36,115,base,'a')
        for s in [-1,1]:
            cursor(s*(675-605*d),79,24,mark if s>0 else base)
        if last:
            with tr(0,0,-22):
                for j in range(13):
                    box(-1100,-570+j*92+v%1*16,2200,42*sm(3,7.3,q),R)
        wipe(6.93,8,q,W)
scenes.extend([switch,chorus])

# III / a pocket atlas. All specimens are drawn in local coordinates.
def bez(start,*curves):
    p=sk.Path().moveTo(*start)
    for c in curves:
        if len(c)==6:p.cubicTo(*c)
        else:p.lineTo(*c)
    return p.close()
def chem(v,x,y,color):
    with tr(x,y,8*sin(v)):
        for j in [0,1]:
            a=series(6)+pi/6
            pts=coord((j-.5)*111+64*np.cos(a),64*np.sin(a))
            poly(pts,K,4,1,True)
            for i,(xx,yy) in enumerate(pts):
                if (i+j)%2==0:line(xx*.89,yy*.82,pts[i-1][0]*.89,pts[i-1][1]*.82,K,2)
                disc(xx,yy,9+3*hit,color)
        for sign in [-1,1]:
            line(111*sign,32*sign,171*sign,62*sign,K,4)
            disc(171*sign,62*sign,18,color)
def eggplant(v):
    p=bez((3,-320),(129,-313,141,-211,188,-103),(225,-10,278,73,263,204),
          (251,338,114,404,-35,392),(-182,382,-301,286,-279,134),(-257,-5,-131,-59,-121,-188),(-114,-280,-53,-311,3,-320))
    path(p,V)
    with tr():
        C.clipPath(p,doAntiAlias=True)
        with tr(10,104,25):
            for j in range(44):
                x=-26+9*j
                line(x,-620,x,660,K,1.5+min(6,j*.2))
        path(bez((-110,-200),(-98,-95,-210,-7,-235,109),(-247,167,-208,176,-200,108),(-184,18,-96,-40,-110,-200)),W)
        oval(-219,191,12,18,W)
        for j in range(8):arc(0,151,176+j*8,25,104,W,2,.7)
    path(p,K,6)
    # Cutaway slides along the major axis
    u=sm(2.5,4.27,v)
    if u>.01:
        with tr(0,30,0,.79*u,.84*u):
            path(p,0xFEE2AD)
            path(p,K,4)
            for i in range(4):
                with tr((-1)**i*(72+14*i),146 if i<2 else 229,32*(-1)**i):
                    for j in range(11):
                        a=tau*j/11
                        oval(38*cos(a),58*sin(a),5,11,K)
            for j in [-1,1]:
                for i in range(12):
                    y=-197+29*i
                    line(j*20,y,j*(56+i*4),y+40,G,2)
    leaf=bez((-122,-207),(-109,-346,-41,-319,-21,-343),(-15,-365,-17,-394,11,-425),
             (42,-412),(3,-359,41,-333,55,-319),(147,-285,126,-241,170,-206),
             (116,-203,76,-226,56,-248),(41,-214,22,-196,-7,-168),(-14,-225),(-41,-249),(-70,-211,-105,-209,-147,-175))
    path(leaf,G);path(leaf,K,5)
    for j in range(5):line(-41+j*15,-299,-65+j*24,-260,K,2)
def tomato(v):
    u=sm(2.2,4,v)
    for sign in (-1,1):
        with tr(sign*39*u,sign*16*u,sign*6*u):
            clip(-375 if sign<0 else -.3,-436,375.4,860)
            p=bez((0,-292),(-237,-376,-375,-132,-352,70),(-330,280,-136,367,0,331),
                  (158,380,349,232,354,42),(367,-207,205,-367,0,-292))
            path(p,R);path(p,K,6)
            with tr():
                C.clipPath(p,doAntiAlias=True)
                for j in range(45):
                    arc(-28,-34,287+j*3,1,156,K,1.5,.77)
                for j in range(14):
                    with tr(-206,-168,-43):
                        oval(j*3,0,48-j*3,18-j,W)
            if u>0:
                with tr(0,24,0,u):
                    disc(0,0,289,H)
                    disc(0,0,270,R,4)
                    for j in range(6):
                        with tr(0,0,60*j+30):
                            lobe=bez((0,-64),(-41,-62,-98,-198,-91,-223),(-58,-262,57,-262,91,-223),
                                     (95,-190,60,-69,0,-64))
                            path(lobe,R)
                            path(lobe,K,2.5)
                            for z in [-1,1]:
                                for i in range(6):
                                    with tr(z*(21+8*i),-111-i*21,25*z):
                                        oval(0,0,6,13,W)
                            oval(0,-202,18,40,H)
                    star(0,0,90,W,6,.51)
    with tr(0,-292-146*u,0,1-.7*u):
        for a in range(5):
            with tr(0,0,72*a,.92,.72):
                p=bez((0,0),(-43,-84,17,-98,5,-181),(53,-143,69,-50,0,0))
                path(p,G);path(p,K,5)
        disc(0,0,27,G)
        line(0,0,30,-84,K,17)
def tabby(v):
    # the ears flick independently, the entire face vibrates with the lower partials
    osc=3*sin(31*v)*voice
    for j in (-1,1):
        with tr(j*194,-172,j*(15+6*sin(2*v+j)),j,1):
            p=bez((-145,-42),(-78,-146,68,-293,89,-263),(109,-213,149,-16,110,69))
            path(p,Y);path(p,K,7)
            path(bez((-52,-56),(-43,-70,53,-195,69,-186),(85,-145,93,-78,70,-28)),H)
    p=bez((0,-292),(-205,-296,-304,-199,-337,-60),(-363,61,-393,180,-241,250),
          (-139,313,134,316,244,245),(357,178,384,82,333,-75),(290,-238,184,-289,0,-292))
    path(p,Y)
    with tr():
        C.clipPath(p,doAntiAlias=True)
        for j in [-1,1]:
            with tr(0,0,0,j,1):
                for i in range(3):
                    y=i*63
                    path(bez((410,y-99),(342,y-94,261,y-44,226,y-42),(239,y-32,346,y-25,410,y-33)),K)
                path(bez((130,-320),(106,-298,74,-169,62,-146),(135,-187,168,-239,198,-315)),K)
                path(bez((0,65),(37,22,112,50,147,91),(181,133,188,209,353,123),(245,350,110,362,-2,350)),W)
        path(bez((-41,-318),(-30,-239,-18,-136,0,-111),(21,-150,35,-239,39,-319)),K)
    path(p,K,7)
    for j in [-1,1]:
        with tr(0,0,0,j,1):
            x=142
            eye=1-.95*exp(-((v-2.4)/.23)**2)-.9*exp(-((v-4.9)/.26)**2)
            with tr(x,-29,0,1,eye):
                oval(0,0,84,89,K)
                oval(0,0,74,79,0xA7CC88)
                oval(0,0,43+hit*5,76,K)
                disc(-15,-42,15,W);disc(15,-19,6,W)
            for i in range(3):
                for h in range(2):disc(76+i*25,108+23*h+(i%2)*12,3.5,K)
            for i in range(3):
                y=92+28*i
                path(sk.Path().moveTo(198,y).quadTo(322,66+i*58,468,33+i*105+osc*3),K,4)
            path(sk.Path().moveTo(0,107).cubicTo(6,139+osc,53,160+osc,70,151),K,5)
    p=bez((-36,76),(-34,60,35,60,38,76),(27,99,7,113,0,113),(-19,111,-28,94,-36,76))
    path(p,K)
    oval(0,80,20,9,H)
def atlas(v):
    i=int(v//8);q=v%8
    if i<3:
        col=[V,R,Y][i]
        guides()
        with tr(-378,26,0,.97+.035*sin(v*1.41)):
            for j in range(3):
                disc(0,0,399+j*19,K,1.3)
            if i==2:
                a=series(260)
                for j in range(8):
                    r=413+16*j+voice*14*np.sin(a*35+v*8)
                    stroke(r*np.cos(a),r*np.sin(a),K,1.4,.8,True)
            else:ticks(0,0,460,120,K,.1*v,13,2)
            u=out(0,1.3,q)
            z=1+expin(6.72,8,q)*13 if i==2 else 1
            with tr(-142*(z-1),29*(z-1)+12*sin(3*v),0,z):
                with tr(0,(1-u)*700,[-25,0,0][i]+4*sin(v*1.6)*(1 if i!=2 else .5),.78+.22*u):
                    [eggplant,tomato,tabby][i](q)
        x=465
        with tr(1180*(1-out(.05,1.5,q))+1220*sm(6.57,7.44,q),0):
            line(102,-353,826,-353,K,3)
            tag('FIG. 0'+str(i+1),107,-410,29,K,-1)
            for k in range(4):disc(684+k*42,-407,14,[V,R,Y,K][k])
            txt(['Eggplant','Tomato','Tabby'][i],x,-203,176,K,'b',width=728)
            tag(['Solanum melongena','Solanum lycopersicum','Felis catus'][i],x,-46,27)
            if i!=2:chem(v,x,128,col)
            else:
                a=np.linspace(-1,1,212)
                for j in range(6):
                    y=np.sin(39*a+v*9)*np.cos(a*pi*.5)*(.2+.8*hit)*89
                    stroke(x+a*320,105+j*7+y,K,2.8)
            word(['NUTRIENTS','ANTIOXIDANTS','PURR'][i],x,342,728,100,(q-3.35)*1.47,col if i<2 else K)
            line(103,437,825,437,K,2)
        if i==2:wipe(7.08,8,q,K,-220,0)
        elif q>7.24:
            with tr(0,0,-20):
                box(-1530+2700*sm(7.24,8.38,q),-1200,470,2400,col)
    else:
        bg(K)
        u=sm(.2,5.48,q)
        with tr(0,0,q*3,2.45-1.45*u):
            p=rng(7).uniform(-1350,1350,(415,2))
            dots(p.tolist(),W,2.7,.76)
            for x,y in p[::13]:star(x,y,10+hit*6,W,4,.105)
            for j in range(10):
                with tr(0,0,18*j):
                    oval(0,0,663+38*sin(q+j),194,W,1.4,.72)

                    a=q*.75+j
                    disc(662*cos(a),194*sin(a),9+(j%4)*3,W)
            disc(0,0,222,K)
            ticks(0,0,238,144,W,v*.1,45,2.4)
        if q<4:
            with tr(0,0,0,.55+.42*out(.1,1.56,q)):gaze(q,sm(0,1.71,q))
        else:
            disc(0,0,150,R)
            txt('you',0,0,86,W,'b')
            polartext('E X I S T E N C E',362,q*9,7,39,W)
        wipe(7.03,8,q,W)
scenes.append(atlas)

def toggles(v):
    if v<24:
        i=int(v/8);q=v%8
        col,paper,spot=[(K,W,R),(W,K,R),(K,R,W)][i]
        bg(paper)
        if q<2.65:
            with tr(0,0,-6+9*sm(0,2.7,q),1+.05*pulse):
                for j in range(-3,4):
                    s=1 if j%2 else -1
                    x=s*(q*209-260)
                    txt('SWITCH',x,222*j,206,col,'d',width=1740,st=0 if j==0 else 2.6)
            disc(-730+1460*sm(.35,2.37,q),0,96,spot)
        else:
            left,right=[('F','M'),('AM','PM'),('S','M')][i]
            u=sm(4.72,5.68,q)
            d=out(2.63,3.76,q)
            with tr(0,0,-12+12*d):
                for j in range(2):
                    x=454*(1 if j else -1)
                    name=right if j else left
                    fill=(u>=.5)==bool(j)
                    col2=col if fill else spot
                    with tr(x,0,0,.88+.12*d+.07*(pulse if fill else 0),d+.01):
                        txt(name,0,0,566,col2,'a',width=691 if i else 541,st=0 if fill else 5)
                        for s in [-1,1]:
                            for j2 in range(3):
                                yy=s*(339+24*j2)
                                line(-350,yy,350,yy,col2,5 if j2==0 else 2)
                with tr(0,0,180*u):
                    disc(0,0,94,spot)
                    for s in [-1,1]:
                        with tr(0,0,90*(1+s)):
                            line(-56,-17,53,-17,paper,9)
                            line(53,-17,29,-42,paper,9)
            if i==1:
                with tr(-440+880*u,-392,180*u):
                    disc(0,0,61,K)
                    disc(0,0,47,W)
                    if u<.5:ticks(0,0,53,18,R,q*.34,13,4)
                    else:disc(23,-19,45,K)
            for j in [-1,1]:cross(882*j,0,18,col,2)
            wipe(7,8,q,[K,R,K][i])
    else:
        bg(K)
        q=v-24
        a=np.linspace(0,pi*2,220)
        for j in range(45):
            d=(j+v*4)%45/45
            r=d**1.8*1310
            ang=a+.12*v
            x=r*np.cos(ang)+176*sin(d*6-v*.5)
            y=r*np.sin(ang)+88*cos(v*.43-d*4)
            stroke(x,y,W if j%7 else R,1+d*17,1,True)
        with tr(0,0,6*sin(v)):
            box(-554,-127,1108,254,K)
            word('TRANCE',0,0,975,211,q*1.5,W,'i')
        wipe(7,8,q,K)
def vibration(v):
    bg(K)
    q=v%8
    u=sm(2,12,v)
    if v<8:
        a=np.linspace(-1130,1130,460)
        for sign in [-1,1]:
            f=R if sign>0 else W
            phase=v*1.82+sign*(1-u)*1.68
            amp=124+79*voice+33*hit
            for j in range(12):
                y=(175*sign*(1-u)+amp*np.sin(a*.0108+phase+j*.062)*np.cos(a*.002+v*.45))
                stroke(a,y,f,6 if not j else 2,1-.071*j)
                if j==0:cursor(0,y[len(y)//2],25,f)
            for i in range(7):
                x=-864+288*i
                line(x,372*sign,x,sign*(371-70*hi),f,2)
        if v>3.05:
            word('VIBRATIONS',0,-430,1254,100,(v-3.16)*1.4,W,'d')
            tag('f(x)  +  f(y)',0,421,29,W)
    else:
        a=np.linspace(-pi,pi,360)
        # a pair of displaced oscillograms become a single orbit
        for z in [-1,1]:
            c=R if z==1 else W
            for j in range(24):
                m=(1-u)*(278+6*j)+j*1.8
                r=302+m*np.cos(a*5+z*v*.63+v*.24+j*.04)
                x=r*np.cos(a)+z*(1-u)*312
                y=r*np.sin(a)
                stroke(x,y,c,1.9,.92,True)
            az=v*.63+z*pi/2
            cursor(*pol(302,az),23,c)
        a=sm(8.12,11.95,v)
        if a>0:
            arc(0,0,392,-90,360*a,W,9)
            ticks(0,0,414,100,W,0,18,2)
            txt('%d%%'%round(100*a),0,0,135,W,'b',maxw=502)
            if v>11.83:
                for side in [-1,1]:
                    with tr(674*side,0,90*side):
                        txt('COMPLETE',0,0,104,W,'d',width=706)
        if v>14.74:
            d=sm(14.74,16,v)
            disc(0,0,1460*d,W)
            for side in [-1,1]:disc(270*side,0,34*d,R if side==1 else K)
def isolated(v):
    # Each recurrence removes a layer. No camera motion after the final cut.
    times=[0,3.51,5.53,7.54,9.54,11.55,16]
    j=sum(v>=a for a in times)-1
    q=v-times[j]
    d=sm(7.55,14.1,v)
    if j<5:
        if j<3:
            with tr(0,0,0,1+v*.032):
                grid(105,K,.18,-v*7,-v*7,1330)
                if j<2:
                    for z in [-1,1]:
                        for i in range(6):oval(0,0,724+i*31,264+12*i,K,1.75,.68)
        if j<4:
            ticks(-270,0,120,96,K,.34*v,16)
            if j==0:ticks(270,0,120,96,R,-.34*v,16)
        if j<1:
            line(-270,0,270,0,K,3)
            for z in [-1,1]:disc(z*270,0,89,K,1.6)
        # Each echo recedes further to the left and loses its colour
        x=270-1460*out(.29,2.4,q)
        if q>.29:
            for h in range(1,15):
                xp=270-1460*out(.29,2.4,q-h*.047)
                disc(xp,-170*sin(pi*clamp((270-xp)/1460)),30,R if j<2 else K,1.7,.9-h*.047)
        if j<3:cursor(x,-170*sin(pi*clamp((270-x)/1460)),35,R if j<2 else K)
        if j<4:
            txt('you',246,-147-(1-out(.08,.77,q))*110,88,R if j<2 else K,'b',o=sm(1.77,.53,q))
        if j<3:
            for i in range(4):cross(-681+i*454,379,8,K,2)
        if j<4:
            with tr(-625,0):
                for i in range(j+1):line(i*23,-22,i*23,22,K,7)
    xx=mix(-270,0,d)
    disc(xx,0,35-27*d,K)
    txt('me',xx,216-154*d,71-34*d,K,'b')
    if j==5:
        s='ISOLATION'
        for i,c in enumerate(s):
            e=sm(0,4.34,q)
            txt(c,(i-4)*(105+91*e),336+24*e,33*(1-e*.24),K,'m',o=sm(0,.85,q)*sm(4.45,3.1,q))
scenes.extend([toggles,vibration,isolated])

# IV / splice earlier figures back together, then change their domain
def sample(j,v):
    if j==0:
        for n in range(7):oval(0,0,272,60+30*n,K,6)
        ticks(0,0,305,80,K,v*.2,30,4)
        disc(*pol(270,v*.4),36,R)
    elif j==1:
        a=np.linspace(-505,505,95)
        for i in range(14):stroke(a,189*np.sin(a/102+v+i*.15),R if i<4 else K,4)
    elif j==2:tabby(v)
    elif j==3:tomato(v)
    elif j==4:
        with tr(0,0,-23):eggplant(v)
    elif j==5:gaze(v,.85)
    elif j==6:
        txt('{ }',0,0,392,K,'m')
        cursor(0,0,81)
    elif j==7:
        disc(0,0,305,K)
        for x in (-99,99):oval(x,-59,25,48,W)
        arc(0,0,183,24,132,W,23)
    else:
        txt('me',0,0,184,K,'b',width=534)
def fragments(v):
    if v<8:
        q=out(.12,1.65,v)
        # A sheet of images in nonsequential order
        with tr(0,0,0,4-3*q):
            for j in range(9):
                ix=[4,6,0,2,8,3,7,1,5][j]
                x=(j%3-1)*605
                y=(j//3-1)*332
                h=sm(3.03+.44*ix,3.75+.44*ix,v)
                with tr(x,y+866*h,(ix-4)*h*13,.49*(q if j!=4 else 1)):
                    if h==1:continue
                    box(-598,-327,1196,654,W)
                    box(-598,-327,1196,654,K,3)
                    tag('0'+str(ix),-554,-272,34,K,-1)
                    clip(-598,-327,1196,654)
                    with tr(0,0,0,.86):sample(ix,v)
        if v>3.2:
            with tr(0,0,-11):
                box(-870,-127,1740,254,R)
                word('FRAGMENTS',0,0,1650,208,(v-3.2)*1.8,W)
        wipe(7.17,8,v,K)
    elif v<16:
        q=v-8; bg(K)
        # A halftone cardioid separates along its medial axis
        x,y=np.meshgrid(np.linspace(-1.26,1.26,59),np.linspace(-1.3,1.3,58))
        mask=(x*x+y*y-1)**3-x*x*y**3<=0
        x=x[mask]*357;y=-y[mask]*357+50
        speed=rng(12).random(len(x))
        dd=np.clip((q-3.25-speed*2)/2.7,0,1)**2
        sig=np.sign(x-36*np.sin(y/51))
        xx=x+dd*(820+900*speed)*sig
        yy=y+dd*210*np.sin(34*speed)
        for j in [-1,1]:
            m=sig==j
            dots(coord(xx[m],yy[m]),R if j==1 else W,11+2*pulse)
        if q<4.5:
            for j in [-1,1]:
                with tr(650*j,0,j*90):
                    txt('maybe',0,0,121,W,'s')
        else:
            txt('null',0,0,144*sm(4.52,7.25,q),W,'m')
    elif v<24:
        q=v-16;bg(K)
        for j in range(18):
            r=250+(j+v*1.3)%18*43
            with tr(0,0,180+q*3+j):
                poly([pol(r,-pi/2+i*tau/3) for i in range(3)],R if j%5==0 else W,3,.9,True)
        ticks(0,0,302,96,R,q*.48,61,3)
        with tr(0,0,0,.85+.11*pulse):
            gaze(q,.87-sm(4,7.99,q)*.81)
        for i in [-1,1]:
            txt('?',i*667,0,340,R,'b')
        wipe(6.8,8,q,W)
    else:
        q=v-24
        guides()
        left=out(.04,1.72,q)
        right=out(.96,2.68,q)
        txt('me',-525*left,-129,204,K,'b',o=left)
        txt('you',525*right,-129,204,R,'b',o=right)
        txt('!=',0,-121,122,K,'m')
        with tr(0,0,0,1+.027*pulse):
            txt('world.unite(me, you)',0,183,95,K,'m')
            xs=np.arange(-82,654,4)
            stroke(xs,270+9*np.sin(xs*.16+v),R,5)
        if q>3.6:
            for j in range(8):
                a=out(3.6+.091*j,4.65+.091*j,q)
                box(-964+(j%2)*(1-a)*1940,-545+j*137,1940*a,138,K)
            word('ILLEGAL',0,-179,1360,287,(q-4.35)*2,R)
            word('ARGUMENTS',0,154,1680,271,(q-5.25)*2,W)
            for j in range(10):
                if q>6.16:box(-1020,455-j*100+hi*52,2130*(q-6.16)/1.9,3+j*.43,R)
def fault(v):
    bg(K)
    if v<8:
        # A memory fault cuts the grid up into ragged scan bands
        for i in range(16):
            with tr(0,-538+i*68):
                clip(-990,0,1980,69)
                d=sin(i*73+int(v*4)*2)*64*hit+sin(v*2.5+i*.63)*v*27
                with tr(d,538-i*68,-v*.12):
                    txt('ILLEGAL',-d*.22,-179,287,R,'d',width=1352)
                    txt('ARGUMENTS',0,154,271,W,'d',width=1680)
        # growing field of misaligned exception windows
        for j in range(17):
            a=out(j*.36,1+j*.36,v)
            if a<=0:continue
            xx=(j*301)%1430-738
            yy=(j*199)%799-409
            with tr(xx,yy,0,a):
                box(-244,-122,488,244,W)
                box(-244,-122,488,244,K,5)
                box(-235,-114,470,45,R)
                line(195,-102,215,-82,K,3);line(215,-102,195,-82,K,3)
                tag('Exception',-211,-90,22,W,-1)
                txt('NaN',0,28,96,K,'m')
        wipe(7.1,8,v,R)
    elif v<16:
        bg(R)
        for j in range(20):
            d=((j+v*1.89)%20)/20
            sc=7.6**(d*2.65-1.62)
            if sc<.13:continue
            with tr(0,0,(d-.5)*(75+75*sin(v*.46)),sc):
                box(-451,-259,902,518,K,9)
                box(-450,-259,900,62,K)
                tag('IllegalArgumentException',-415,-228,26,W,-1)
                for i in range(3):disc(399-i*36,-228,10,W)
        with tr(0,0,0,.39+.11*hit):gaze(v,1)
    elif v<24:
        with tr(0,0,-v*5,1.33):
            grid(116,R,.62,0,0,1200)
            wire(v,496,W,R,1,142,99)
        for j in range(16):
            y=(j*178+v*380)%1200-600
            x=sin(18*j+floor(v*2))*611
            box(x-457,y,848,1+hi*10,R if j%4 else W)
        for sign in [-1,1]:
            with tr(810*sign,0,sign*90):
                box(-460,-46,920,92,K)
                tag('E R R O R   /   E R R O R',0,0,30,W)
    else:
        q=v-24
        # Progressive collapse to a single cursor
        for i in range(11):
            d=(i+v*1.7)%11/11
            with tr(0,0,(d-.5)*38,1-sm(5,8,q)*.98):
                x=1156*d**1.35
                box(-x,-x*.56,2*x,x*1.12,R if i%2 else W,2.2+8*d)
        for i in range(6):
            a=sm(1+i*.6,2+i*.6,q)
            if a<1:
                with tr(0,(i-2.5)*142,0,1,1-a):
                    txt('01011010' if i%2 else '10100101',0,0,125,R if i%3==0 else W,'m',width=902)
        cursor(0,0,22+hi*26)
scenes.extend([fragments,fault])

def executions(v):
    if v>=24:
        j=int(v-24);u=(v-24)%1
        if j<6:
            k0,k1,k2=[(W,K,R),(K,W,R),(R,K,W)][j%3]
            bg(k0)
            with tr(0,0,0,1+.32*(1-out(0,.56,u))+.09*expin(.6,1,u)):
                ticks(0,0,412,72,k1,.4*v,26,3)
                for m in range(j+1):arc(0,0,380,m*60-90,53,k2,13)
                disc(0,0,344,k1)
                txt(str(j+1),-4,0,495,k0,['b','a','s','d','b','a'][j])
            for z in [-1,1]:
                with tr(z*697,0,z*90):
                    txt(['EIN','DOS','TROIS','NE','FEM','LIU'][j],0,0,153,k1,'d',width=632)
        else:
            bg(K)
            q=v-30
            with tr(0,0,0,1+expin(.91,1.75,q)*7):
                word('EXECUTION',0,0,1794,384,q*2.95,R,'d',.036)
                for z in [-1,1]:line(-900,260*z,900,260*z,W,4)
        return
    j=int(v/2);q=v-j*2
    u=out(0,1.03,q)
    base,pen,spot=[(W,K,R),(K,W,R),(K,R,W),(R,K,W),(W,K,R),(K,W,R),
                   (R,K,W),(K,W,R),(K,R,W),(W,K,R),(K,W,R),(R,K,W)][j]
    bg(base)
    def exe(col=pen,x=0,y=0,h=313,w=1676,st=0):txt('EXECUTION',x,y,h,col,'d',w,st)
    if j==0:
        with tr(0,0,-7):
            for sign in [-1,1]:
                with tr(sign*73*sm(.42,1.7,q),sign*46*sm(.4,1.8,q)):
                    clip(-1200,-750 if sign<0 else 0,2400,750)
                    exe(w=1593)
            line(-1200,0,-1200+2400*u,0,spot,11)
    elif j==1:
        for i in range(-2,3):
            exe(spot if i==0 else pen,(1-u)*(i*610),i*168,143,1472,0 if i==0 else 3.5)
    elif j==2:
        with tr(0,0,107*u-115+6*q):
            for i in range(8):
                with tr(0,0,-12*i*q):
                    exe(pen if i!=7 else spot,h=310,w=1600,st=3.1)
            exe()
    elif j==3:
        z=1-.88*sm(.28,1.87,q)
        for sign in [-1,1]:
            x=sign*(872*z+42)
            for k in range(19):box(x+sign*k*27,-326,7+(k%5)*3,652,pen)
        exe(h=587,w=1630*z)
    elif j==4:
        exe()
        with tr():
            clipdisc(0,0,1360*sm(0,1.97,q))
            bg_limit=1360*sm(0,1.97,q)
            disc(0,0,bg_limit,pen)
            exe(base)
        disc(0,0,1360*sm(0,1.97,q),spot,13)
    elif j==5:
        for i,c in enumerate('EXECUTION'):
            dt=sm(.2+i*.07,1.99,q)
            with tr((i-4)*190,dt*448*(-1)**i,(i-4)*dt*18):
                txt(c,0,0,348,pen if i%2 else spot,'d',152)
    elif j==6:
        with tr():
            x=941-1860*sm(.36,1.92,q)
            clip(-960,-500,960+x,1000)
            exe()
        box(x-20,-240,40,480,spot)
        for n in range(11):
            box(x+22+n*43,-227+25*n,16,410-22*n,pen)
    elif j==7:
        for m in range(9):
            a=(m+q*1.3)%9/9
            with tr(0,0,a*26-10,.08*17**a):
                box(-842,-422,1684,844,pen,8)
                for z in [-1,1]:exe(spot if m%3==0 else pen,0,z*359,101,1509)
    elif j==8:
        for i in range(11):
            z=sm(0,1.92,q)
            sc=max(.004,(1-z)*(1-.07*i))
            with tr(0,0,i*(.22+8*z)+q*13,sc):
                exe(pen if i%2==0 else spot,st=4.3)
        disc(0,0,57*sm(.8,1.97,q),spot)
    elif j==9:
        exe()
        with tr(0,0,-12):
            for n in [-1,0,1]:
                box(-930+2120*(1-out(.17+n*.2,1.21+n*.2,q)),n*179-77,1860,155,spot)
            if q>.85:exe(base,h=352,w=1468)
    elif j==10:
        for k in range(32):
            with tr():
                clip(-957+k*60,-466,60,932)
                d=sm(.16+(k*13%32)*.027,1.15+(k*13%32)*.027,q)
                exe(y=d*804*(-1)**k)
        line(-922,-247+494*sm(.24,1.89,q),922,-247+494*sm(.24,1.89,q),spot,7)
    else:
        exe(h=264,w=1290)
        for sign in [-1,1]:
            x=(791+412*(1-u))*sign
            poly([(x-sign*129,-233),(x,-233),(x,233),(x-sign*129,233)],spot,33)
            for z in [-1,1]:cross(x,z*303,14,pen,3)
    # counter rail, cut to the attack
    if j not in (1,2,7,8):
        tag('%02d / 12'%(j+1),-872,-445,27,pen,-1)
        for i in range(12):
            box(163+i*61,431,47,16,spot if i<=j else pen)
def reprise(v):chorus(v,True)
scenes.extend([executions,reprise])

# V / the zero set. In polar coordinates (x²+y²-1)³=x²y³ becomes
# r² - r sin(t) |cos(t)|^(2/3) - 1 = 0 for r>0.
def locus(t,sz=333):
    a=np.cos(t);c=np.sin(t)
    f=c*abs(a)**(2/3)
    r=.5*(f+np.sqrt(f*f+4))*sz
    return a*r, -c*r
def lovetype(q,ask):
    bg(W if not ask else K)
    fg,base=(K,W) if not ask else (W,K)
    if q<3.85:
        guides(fg)
        eq=['πr²','cos θ','x + y','tan x','a² + b²','d / dx','(x, y)','lim x','y = f(x)','2πr','x³','sin θ']
        if ask:eq=['?']*12
        for i in range(12):
            with tr(0,0,i*30+q*12):
                r=393+43*sin(i*3+q*2.37)
                line(0,-r+80,0,-247,fg,1.6,.61)
                txt(eq[i],0,-r,97 if ask else 66,R if i%3==1 else fg,'s',maxw=191)
        disc(0,0,236,fg)
        ticks(0,0,242,112,fg,q*.47,18)
        txt('?' if ask else 'f(x)',0,-13,307 if ask else 143,base,'b')
        for side in [-1,1]:
            with tr(690*side,0,side*90):
                word('QUESTION' if ask else 'STUDY',0,0,731,136,q*1.8,fg)
    else:
        q-=3.85
        with tr(0,0,-7):
            # the long vowel swells across three offset impressions
            for i in [-2,-1,1,2]:
                txt('love',i*93*sin(q),305*i,317,fg,'b',width=1200,st=2.5,o=.66)
            box(-1050,-179,2100,358,base)
            txt('love',0,0,373+49*voice,R,'b',width=1254+161*sin(q*4))
            for s in (-1,1):star(809*s,19,86+40*hit,fg,9,.23,q*1.3)
def heartframe(q):
    bg()
    guides()
    grid(83,K,.11,0,49,1162)
    line(-1060,49,1060,49,K,1.8,.53)
    line(0,-670,0,670,K,1.8,.53)
    for i in range(-11,12):
        line(i*83,42,i*83,56,K,1.5)
        line(-7,49+i*83,7,49+i*83,K,1.5)
    txt('x',848,82,34,K,'s');txt('y',33,-456,34,K,'s')
    # Build a full perimeter then set the black point in continuous motion.
    z=sm(.84,7.85,q)
    a=np.linspace(-pi/2,-pi/2+tau*z,max(4,int(740*z)))
    x,y=locus(a)
    for j in range(1,5):
        amp=1+j*(.009+.004*hit)
        stroke(x*amp,49+y*amp,K,1.2,.39-j*.046)
    stroke(x,49+y,K,7)
    with tr(0,-434):
        box(-457,-56,914,114,W)
        txt('(x² + y² - 1)³ = x²y³',0,0,67,K,'s')
        if q<2.1:box(-457+914*out(.01,2.1,q),-57,920,118,W)
    f=-pi/2+tau*z+max(q-7.85,0)*.956
    x0,y0=locus(f)
    disc(x0,y0+49,23,K)
    disc(x0,y0+49,37,K,1.4)
    if q<12:
        # a flying tangent with no remaining constraint
        d=sm(7.56,11.87,q)
        x1=1132*d
        y1=48-250*d-78*sin(d*pi*2)
        if d>.01:
            p=np.linspace(0,d,152)
            stroke(p*1132,48-250*p-78*np.sin(p*tau),R,2.8,sm(1,.73,d))
        cursor(x1,y1,27+4*pulse)
        txt('you',x1+8,y1-78,61,R,'b')
    if q>9.35:
        txt('me',0,39,94,K,'b',o=sm(9.35,10.43,q))
        for j in [-1,1]:
            with tr(618*j,49,90*j):
                s=sm(10.6,12.1,q)
                if s:txt('LOVE',0,0,88*s,K,'d',width=436)
def theorem(v):
    if v<16:lovetype(v%8,v>8)
    else:heartframe(v-16)
def coda(v):
    # Keep the loop alive in the instrumental, strip it back to the title.
    if v<4.5:
        heartframe(v+16.5)
        if v>2.8:
            u=sm(2.8,4.5,v)
            box(-961,-541,1922,1082,W,0,u)
            xs,ys=locus(np.linspace(-pi/2,1.5*pi,510))
            stroke(xs,ys+49,K,6,u)
            xx,yy=locus(1.5*pi+(16.5+v-7.85)*.956)
            disc(xx,yy+49,22,K,0,u)
            txt('me',0,39,94,K,'b',o=u)
    elif v<12.5:
        q=v-4.5
        a=np.linspace(-pi/2,pi*1.5,496)
        x,y=locus(a)
        u=sm(0,6.88,q)
        for i in range(9):
            r=1+i*(.014+.037*sin(pi*u))
            xh=mix(x,285*np.cos(a),u)*r
            yh=mix(y+49,-285*np.sin(a),u)*r
            d=round(115*u)
            if i==0:
                stroke(xh,yh,K,6,1-u)
                continue
            for st,en in [(0,249),(248,495)]:
                stroke(xh[st+d:en-d],yh[st+d:en-d],K,1.7)
        tt=-pi/2+tau+(21-7.85+q)*.956
        x0,y0=locus(tt)
        disc(mix(x0,0,u),mix(y0+49,0,u),22,K)
        for sign in [-1,1]:
            txt('(' if sign==-1 else ')',285*sign,0,289,K,'m',o=u)
        txt('me',0,39*(1-u),94,K,'b',o=1-sm(.05,.58,u))
    else:
        q=v-12.5
        d=sm(.0,2.4,q)
        g=sm(10,13,q)
        y=-27*g
        # fixed code cells, including the semicolon and the deletion point
        a=79;ht=112
        x0=-8.5*a
        delete=sm(19.18,20.05,q)
        shift=delete*a
        def char(c,xx,col=K,opacity=1,sz=ht):
            if c in '()':hh=sz*1.13;yy=2
            elif c=='.':hh=sz*.19;yy=29
            elif c==';':hh=sz*.77;yy=18
            elif c in 'ld':hh=sz*.89;yy=-10
            elif c=='t':hh=sz*.82;yy=-6
            else:hh=sz*.71;yy=0
            txt(c,xx,y+yy,hh,col,'m',width=60 if c in 'me' else 0,o=opacity,maxw=76)
        if q<3:
            disc(0,0,22*(1-d),K)
        for i,c in enumerate('world.execute'):
            e=out(1.5+i*.55,2.3+i*.55,q)
            if e:char(c,x0+i*a+shift,K,e)
        for i in (13,16):
            start=285*(1 if i==16 else -1)
            xx=mix(start,x0+i*a,d)+(1 if i==13 else -1)*shift
            char('(' if i==13 else ')',xx,K,1,289-177*d)
        if q>9.16:
            char(';',x0+17*a-shift,K,sm(9.16,9.56,q))
        for idx,c in enumerate('me'):
            if q<18.8:
                e=out(2.68+idx*.34,3.29+idx*.34,q)
                char(c,x0+(14+idx)*a,rgb(K,R,sm(16.86,18.12,q)),e)
            elif q<19.74:
                with tr():
                    clip(-900,-191,900+610*(1-sm(18.8,19.6,q)),362)
                    char(c,x0+(14+idx)*a,R)
        if 10<q<18.6:
            if (q-.5)%2<1:box(749,y-63,10,119,R)
        if 18.1<q<21:
            line(405+25*delete,y+80,545-25*delete,y+80,R,5,sm(20.38,19.6,q))
        if q>20.26:
            box(-965,-541,1930,1082,K,0,sm(20.26,22.17,q))
scenes.extend([theorem,coda])
