"""Shared camera, vector mattes and kinetic typography. All times in beats."""
from drawing import *
def interp(t,*keys):
    for a,b in zip(keys,keys[1:]):
        if t<=b[0]:return mix(a[1],b[1],sm(a[0],b[0],t))
    return keys[-1][1]
def envelope(t,start,end,fade=.74):
    return sm(start,start+fade,t)*sm(end,end-fade,t)
def cam(t,*keys):
    """Keys are (beat, x, y, roll, zoom). Cubic velocity at interior keys."""
    u=[i for i,v in enumerate(keys) if v[0]<=t]
    if not u or u[-1]==len(keys)-1:return tr(*keys[0 if not u else -1][1:])
    i=u[-1]
    a,b=keys[i:i+2];c=keys[max(0,i-1)];d=keys[min(i+2,len(keys)-1)]
    h=b[0]-a[0];f=(t-a[0])/h
    def value(k):
        va=0 if i==0 else (b[k]-c[k])/(b[0]-c[0])
        vb=0 if i+2==len(keys) else (d[k]-a[k])/(d[0]-a[0])
        return mix(a[k],b[k],f*f*(3-2*f))+h*f*(1-f)*((1-f)*va-f*vb)
    return tr(*[value(k) for k in range(1,5)])
def caption(s,x,y,h,t,start,end,col=K,f='m',width=0,ang=0,slide=52,fade=.78):
    if start<t<end:
        a=sm(start,start+fade,t);d=sm(end-fade,end,t)
        with tr(x,y+slide*(1-a-d),ang):
            txt(s,0,0,h,col,f,width=width,o=a*(1-d))
def link(t,a,b,left,right,mode='gate',anchor=(0,0),edge=R):
    """Expose the next live set behind a growing aperture, fold, or split."""
    if t<=a:return left(t)
    if t>=b:return right(t)
    u=sm(a,b,t)
    with tr():left(t)
    with tr():
        if mode=='lens':
            x,y=anchor
            r=hypot(967+abs(x),548+abs(y))*u
            with tr():
                clipdisc(x,y,r)
                right(t)
            disc(x,y,r,edge,3+11*sin(pi*u))
            arc(x,y,r+11,720*u,111,edge,2)
        else:
            if mode=='gate':
                pathmask=sk.Path()
                for j in range(7):
                    x=mix(-1280,1230,sm(j*.04,.76+j*.04,u))
                    y=j*156-545
                    pathmask.addRect(sk.Rect.MakeLTRB(-1300,y,x,y+157))
            elif mode=='split':
                pathmask=sk.Path()
                for j in range(14):
                    w=2400*sm(.13*sin(j*2.4)+.13,.87+.12*sin(j),u)
                    x=-1100 if j%2 else 1100-w
                    pathmask.addRect(sk.Rect.MakeXYWH(x,j*78-544,w,79))
            else:
                x=mix(-1400,1400,u)
                pathmask=sk.Path.Polygon([(-1650,-660),(x+351,-660),(x-351,660),(-1650,660)],True)
            with tr():
                C.clipPath(pathmask,doAntiAlias=True)
                right(t)
            path(pathmask,edge,2+5*sin(pi*u))
def wheel(t,r,amount,col,spin=1):
    if amount<=0:return
    for j in range(3):
        arc(0,0,r+12*j,t*spin*35+120*j,86*amount,col,2+j,amount)
def guide(x,y,d,col=K,op=1):
    line(x,y,x+72*d,y-72,col,1.8,op)
    line(x+72*d,y-72,x+177*d,y-72,col,1.8,op)
    disc(x,y,5,col,0,op)
def glyphring(text,r,deg,steps,h,k=K,o=1,f='m'):
    if o<.01:return
    for i,c in enumerate(text):
        if c!=' ':
            with tr(0,0,deg+(i-(len(text)-1)/2)*steps):
                txt(c,0,-r,h,k,f,o=o)
def strand(xs,ys,col,w=6,start=0,stop=1):
    m=len(xs)-1
    if start<stop:stroke(xs[round(m*start):round(m*stop)+1],ys[round(m*start):round(m*stop)+1],col,w)
def glint(x,y,r,col=R):
    disc(x,y,r+12+11*S.transient,col,1.8,.52)
    disc(x,y,r,col)
    disc(x-r*.29,y-r*.35,r*.18,W)
def ribbon(xs,ys,col,width):
    dx=np.gradient(xs);dy=np.gradient(ys);m=np.maximum(.002,np.hypot(dx,dy))
    a=width*dy/m;b=width*dx/m
    poly(coord(xs-a,ys+b)+coord(xs+a,ys-b)[::-1],col)

@contextmanager
def plane(x=0,y=0,z=0,yaw=0,pitch=0,roll=0,focus=1740):
    """Project a real plane after yaw/pitch and before the camera's dolly."""
    dx=-sin(yaw)*cos(pitch);dy=sin(pitch)
    matrix=sk.Matrix.MakeAll(cos(yaw),0,x, sin(yaw)*sin(pitch),cos(pitch),y,
                             dx/focus,dy/focus,1+z/focus)
    with tr(0,0,roll):
        C.concat(matrix)
        yield
