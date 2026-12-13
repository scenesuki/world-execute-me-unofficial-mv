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
def bez(start,*curves):
    p=sk.Path().moveTo(*start)
    for c in curves:
        if len(c)==6:p.cubicTo(*c)
        else:p.lineTo(*c)
    return p.close()
# In polar coordinates (x²+y²-1)³=x²y³ gives r² - f r^(5/3) - 1 = 0.
# Newton steps keep the positive root at every angle, including the cusps.
def locus(t,sz=333):
    a=np.cos(t);c=np.sin(t)
    f=c*abs(a)**(2/3)
    r=1.
    for _ in range(6):
        h=f*r**(2/3)
        r-=(r*r-r*h-1)/(2*r-5*h/3)
    return a*r*sz,-c*r*sz
