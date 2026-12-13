"""A memory is sampled along a spiral. Its gaps survive every replay."""
from movement import *
from interlude import likeness,torus
from life import cosmos,resonance,fruit,section
from execution import execute,plates

def motif(i,q):
    if i==0:
        a=np.linspace(0,tau,136)[None,:]
        f=np.arange(24)[:,None]
        x=(245+7*f)*np.sin(a)
        y=(151+6*f)*np.sin(2*a+q*.23)
        strands(x,y,K,6)
    elif i==1:
        with tr(0,0,0,1.34):torus(q,.78,K)
    elif i==2:resonance(q,True)
    elif i==3:section(q)
    elif i==4:fruit(.22,False)
    elif i==5:likeness(q,sm(2,5,q),True)
    elif i==6:
        txt('( )',0,0,457,K,'m')
        disc(0,0,71,R)
    elif i==7:
        for j in range(22):
            a=np.linspace(-1,1,102)
            stroke(a*426,289*np.sin(a*4+q+j*.08),R if j<4 else K,6)
    else:txt('me',0,0,178,K,'b',553)

def trace_archive(q):
    # A single Archimedean spiral, erased continuously from the outside in.
    erase=sm(3.61,14.64,q)
    spin=q*.55-4*sm(8,14,q)
    a=np.linspace(0,1-erase,1201)
    r=126+894*a
    p=spin+a*tau*5
    for j in range(5):
        rr=r+j*10
        stroke(rr*np.cos(p),rr*np.sin(p),K,2 if j else 6,.83)
    for j in range(11):
        loc=1-(j+.3)/11
        if loc>1-erase:continue
        x,y=pol(149+894*loc,spin+loc*tau*5)
        rad=(76+loc*46)*sm(0,.048,1-erase-loc)
        if rad<2:continue
        with tr(x,y,5*cos(q+j),rad/406):
            disc(0,0,417,W)
            with tr():
                clipdisc(0,0,403)
                motif(j%8,q)
    if 0<erase<1:
        xx,yy=pol(r[-1],p[-1])
        line(1154,-854,xx,yy,K,12)
        line(1154,-854,xx,yy,W,5)
        disc(xx,yy,39,K)
        glint(xx,yy,23)
        # Chaff keeps its direction after the reading point has passed.
        g=rng(159)
        e,b=g.random((2,150))
        d=e*314
        dots(coord(xx+d*np.cos(b*4+p[-1]),yy+d*np.sin(b*4+p[-1])),R,5,.75)

def archive(t):
    q=t-255
    bg()
    z=sm(0,3.42,q)*sm(15.6,12.15,q)
    if z>0:
        with cam(q,(0,0,0,0,.1),(3.42,-246,-97,-11,1.03),(6.44,316,26,17,1.46),
                 (9.82,183,-25,57,1),(13.42,0,0,78,1.27),(15.6,0,0,91,.03)):
            with tr(0,0,0,z):trace_archive(q)
    fade=sm(15.63,13.21,q)
    x=interp(q,(0,0),(3.42,-246),(6.44,316),(9.82,183),(13.42,0))
    y=interp(q,(0,0),(3.42,-97),(6.44,26),(9.82,-25),(13.42,0))
    with tr(x,y):
        disc(0,22,113,W,0,fade)
        disc(0,0,9+10*z,K,0,fade)
        txt('me',0,59,40,K,'b',o=fade)
    if q>12.48:
        u=sm(12.48,16.02,q)
        # The graph loses terms. The missing focal point is never restored.
        with tr():
            mask=sk.Path()
            for i in range(13):
                w=1940*sm(.027*i,.63+.027*i,u)
                mask.addRect(sk.Rect.MakeXYWH(-970 if i%2 else 970-w,i*84-544,w,85))
            C.clipPath(mask)
            bg(K)
            with cam(q,(12,0,0,0,.5),(17,0,0,0,.88),(21,0,0,0,1.03),
                     (26,-58,0,-23,1.16),(30,0,0,-51,1.74)):
                loss=sm(12.6,16,q)
                cosmos(2.31+.25*sin(q*4),loss)
            if q>16:
                u=sm(16,21.31,q)
                disc(0,0,244*u,K)
                disc(0,0,183*u,W,2)
                disc(0,0,49,R,4,u)
                line(-35,-36,35,36,R,5,u)
                glyphring('null',124,0,24,40,W,u)
            if q>21:
                x=np.linspace(-1200,1200,251)
                k=sm(21.5,25.91,q)
                y=32*np.sin(x*.04+q*7)+k*119*np.tanh(x*.02)
                for j in range(12):stroke(x,y*j/6,R,3,k*.87)
                if q>24:illegal(q-27)

def illegal(q):
    u=sm(-3,1.6,q)
    if u<=0:return
    box(-988,-554*u,1976,1108*u,K)
    for j in range(16):
        y=-480+j*60
        with tr(0,y):
            clip(-978,0,1956,60.3)
            k=sm(1.4,6.6,q)
            e=(1-u)*(1-2*(j%2))*1962+k*(571*sin(5*j+2*q)+81*sin(j+q*17))
            with tr(e,-y):
                txt('ILLEGAL',0,-171,286,R,'d',1360,o=u)
                txt('ARGUMENTS',0,158,269,W,'d',1668,o=u)

def fault(t):
    v=t-287
    bg(K)
    if v<4.8:
        illegal(v+5)
        box(-969,-543,1938,1086,K,0,sm(3.11,4.77,v))
    # A folded coordinate surface tears away from the last fault line.
    if v<26:
        a=np.linspace(-1,1,120)[None,:]
        h=np.linspace(-1,1,28)[:,None]
        lens=Lens((390*cos(v*.49),-423*sin(v*.67),-986+448*sin(v*.53)),roll=v*.15)
        paths=[]
        for s in (-1,1):
            w=sm(0,7,v)*sm(26,21,v)
            x=s*(125+812*(a+1)*.5+83*np.sin(h*3+v*.65))
            y=1063*h+151*np.sin(a*4+v*.82)
            z=184*np.sin(4*h+v*1.04)+244*np.cos(a*3+v)+82*a*h
            xyz=np.stack((x,y,z),-1)
            for j,curve in enumerate(xyz):
                paths.append((curve,R if j%6==0 else W,3,w))
            for j in range(0,120,5):
                paths.append((xyz[:,j],W,1.6,w*.73))
        lens.paint(paths)
    if v>1:
        u=envelope(v,1,24,3.63)
        if u:
            with tr(0,0,0,.19+1.01*sm(1,12,v)):
                for j in range(13):
                    d=(j+.95*v)%13/13
                    side=1190*d**2
                    with tr(0,0,d*58-23+17*sin(.48*v)):
                        for sign in (-1,1):
                            x=side*sign
                            poly([(x*.47,-side*.72),(x,-side*.72),(x,side*.72),(x*.47,side*.72)],R if j%4==1 else W,3+6*d,u*sin(pi*d))
            txt('NaN',0,0,146,W,'m',o=envelope(v,4,11.2,1))
    if 10<v<27:
        k=envelope(v,10,26.8,4.4)
        with tr(0,0,-6*v,k):wire(v,436,W,R,1,126,83+17*S.note)
    if v>22:
        d=sm(22,31.76,v)
        with tr(0,0,0,d):plates(0,W,K)

def rupture(t):
    if t<287:archive(t)
    elif t<319.25:fault(t)
    elif t<351:execute(t)
    else:
        from climax import collapse
        collapse(t)
