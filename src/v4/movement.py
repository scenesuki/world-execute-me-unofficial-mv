"""Moving curves, etched surfaces and depth-dependent ink for the middle verse."""
from camera import *
from spatial import Lens
from score import recent

def strands(xx,yy,color,width,opacity=1):
    # Draw many separate curves without ever joining the last point of one
    # to the first of the next. Vertices are sampled on the surface itself.
    if opacity<=0:return
    p=sk.Path()
    for x,y in zip(xx,yy):
        p.addPoly(list(zip(x.tolist(),y.tolist())),False)
    path(p,color,width,opacity)

def braid(q,origin,dest,count=17,bend=126,alpha=1,inkcol=K):
    u=np.linspace(0,1,110)[None,:]
    v=np.linspace(-1,1,count)[:,None]
    a=np.sin(pi*u)
    yy=mix(origin[1],dest[1],u)+a*(bend*np.sin(5.6*u+q+v*.9)+v*43)
    xx=mix(origin[0],dest[0],u)+a*v*61
    strands(xx,yy,inkcol,1.65,alpha)
    for age,power,key in recent(50):
        j=round(key)%count
        i=round(age*109)
        disc(xx[j,i],yy[j,i],3+power*10,R,0,alpha*(1-age))

def seedfield(q,amount,center,col=K):
    # Particles released from different ellipses arrive at one red point.
    g=rng(73)
    a,b,c=g.random((3,270))
    d=np.clip((amount-.52*b)/.48,0,1)
    u=d*d*(3-2*d)
    phi=a*tau+q*.2
    x=mix((160+380*c)*np.cos(phi),center[0],u)
    y=mix((160+380*c)*np.sin(phi),center[1],u)
    y+=np.sin(pi*u)*(b-.5)*498
    for j in range(3):
        m=(c>=j/3)&(c<(j+1)/3)&(u<1)
        dots(coord(x[m],y[m]),col,3+j*4,sm(0,.16,amount))
