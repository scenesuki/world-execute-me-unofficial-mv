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
class Frame:
    frame=0
    note=held=drum=melody=0.
    canvas = None
    pulse = hit = hi = voice = transient = tone = 0.
class Canvas:
    def __getattr__(self, name):
        return getattr(S.canvas, name)
C = Canvas()
S = Frame()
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
def bg(k=W):C.drawColor(0xff000000|k)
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
        disc(x,y,r+9+4*S.pulse,col,1.8)
        disc(x,y,r+15+14*S.pulse,col,1,.34)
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
def formula(s,x,y,h=30,col=K):txt(s,x,y,h,col,'s')
def tag(s,x,y,h=20,col=K,align=0):
    txt(s,x,y,h,col,'m',align=align,tracking=16)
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
def socket(x,y,k):
    with tr(x,y):
        box(-106,-78,212,156,W)
        box(-106,-78,212,156,k,6)
        for i in [-1,1]:
            box(-55*i-13,-37,26,74,k)
            for j in [-1,1]:disc(i*89,j*60,4,k)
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
    cursor(*loc[0],24+9*S.pulse,accent)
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
        disc(x,0,78+21*S.hit,K)
        disc(x-43,-44,25,W)
    path(p,K,10)
    for j in range(17):
        x=(j/16-.5)*820
        y=-(1-(x/w)**2)*h*1.12
        line(x,y,x*1.05,y-29-16*cos(x/327),K,6)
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
                disc(xx,yy,9+3*S.hit,color)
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
    osc=3*sin(31*v)*S.voice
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
                oval(0,0,43+S.hit*5,76,K)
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
# V / the zero set. In polar coordinates (x²+y²-1)³=x²y³ becomes
# r² - r sin(t) |cos(t)|^(2/3) - 1 = 0 for r>0.
def locus(t,sz=333):
    a=np.cos(t);c=np.sin(t)
    f=c*abs(a)**(2/3)
    r=.5*(f+np.sqrt(f*f+4))*sz
    return a*r, -c*r
