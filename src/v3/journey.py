"""One point from the lattice, through a wave, a pupil and a watch, to the orrery."""
from drawing import *
from camera import *
from spatial import orbit_world,note_trail
def maths(t):
    bg()
    with cam(t,(62,0,0,0,1),(67,-296,4,-6,1.05),(69,-222,0,-3,.93),
             (72.6,0,0,0,1),(79,0,0,0,1),(83,36,9,-6,1.07),
             (90,0,0,0,1),(95,0,0,0,1),(99,0,0,-4,1),(103,0,0,0,1)):
        if t<71.86:
            axis=np.arange(-3,4)
            x,y,z=[i.flatten() for i in np.meshgrid(axis,axis,axis)]
            a=sm(63.25,65,t);d=sm(65.15,66.87,t);g=sm(66.85,68.7,t)
            pts,depth=proj(98*x*a,98*y*d,98*z*g,(t-65)*.49*g,.54*g)
            u=sm(69,71.85,t)
            # Each of the 343 particles retains its index, even when flattened.
            phi=series(343)+pi/2
            pts=mix(pts,np.stack((276*np.cos(phi),276*np.sin(phi)),axis=1),u)
            if g>.01 and u<.99:
                for i in [0,6]:
                    for l in [0,6]:
                        for dim in range(3):
                            ix=[i,l];ix.insert(dim,slice(None))
                            poly(pts.reshape(7,7,7,2)[tuple(ix)].tolist(),K,2.4,g*(1-u))
            dots(pts.tolist(),K,19-12*u)
            cursor(*pts[0],22)
            h=sm(62.81,64.64,t)*sm(70.71,69,t)
            if h>.02:
                with tr(779,13,0,h):
                    txt(str(int(a>.5)+int(d>.5)+int(g>.5)),0,-95,258,K,'b')
                    line(-241,101,241,101,K,3)
                    tag('DIMENSION',0,170,27,R)
                    for j,w in enumerate((a,d,g)):
                        box(-142+109*j,256,79,9,K,1.6)
                        box(-142+109*j,256,79*w,9,R)
        else:curve(t)
def wave(t,s):
    # s has a single material meaning along the entire ink stroke, in [-1,1].
    k=max(.000001,1-sm(74.37,78.7,t))
    a=s*pi
    x=np.sin(a*k)*276/k
    y=276*((1-np.cos(a*k))/k-k)
    amp=sm(78.78,80.72,t)
    x=x*(1+amp*.44)
    y=y+amp*178*np.sin(x/143-.91*(t-79))
    m=sm(85.35,88.4,t)
    x=mix(x,537*np.sin(a),m)
    y=mix(y,251*np.sin(a*2),m)
    # The two loops gradually unspool as the current switches.
    ac=sm(93.12,96.6,t)
    x=mix(x,1270*s,ac)
    y=mix(y,181*np.sin(14*s-2.5*(t-96)),ac)
    return x,y*(1-sm(99.72,101.23,t))
def bead(t):
    return interp(t,(71.85,1),(73.55,-.51),(74.6,.64),(78.9,0),(81.68,-.41),
                 (86,.44),(89,1),(92,-.97),(94,0),(98,-.47),(102,0))
def curve(t):
    s=np.linspace(-1,1,465)
    x,y=wave(t,s)
    idx=bead(t)
    # At the circular seam +pi and -pi denote the same point.
    u=sm(79.24,78.21,t)*sm(71.85,72.32,t)
    h=sm(85.62,84.7,t)*sm(78.83,79.49,t)
    if u:
        dx=np.gradient(x);dy=np.gradient(y);L=np.hypot(dx,dy)
        nx=dy/L;ny=-dx/L
        for z in [-1,1]:stroke(x+nx*22*z,y+ny*22*z,K,1.6,u*.72)
        seg(coord((x[::8,None]+nx[::8,None]*[-15,15]).ravel(),
                  (y[::8,None]+ny[::8,None]*[-15,15]).ravel()),K,2,u)
        op=sm(74.94,74,t)*u
        if op:
            glyphring('CIRCUMFERENCE',386,(t-72)*25,8.5,46,K,op)
            line(0,0,276,0,K,3,op);disc(0,0,7,K,0,op)
            txt('r',129,-43,56,K,'s',o=op)
    caption('2πr',0,362,89,t,74.22,79.41,f='s')
    if h>0:
        line(-1270,0,1270,0,K,1.6,h*.61);line(0,-600,0,600,K,1.6,h*.61)
        for k in range(-12,13):line(75*k,-9,75*k,9,K,2,h)
    op=envelope(t,79.4,86,1.25)+envelope(t,94.7,100.85,.9)
    if op>0:
        for i in range(1,10):
            stroke(x,y-i*9+23*np.sin(s*7+t*i*.12),K,1.45,op*(.55-.05*i))
    u=envelope(t,86.32,95.56,1.63)
    if u:
        for j in range(16):
            r=1+u*(j+1)*(.042+.013*sin(t*.95+j*.24))
            stroke(x*r,y*r,R if j in (4,5) else K,2,.65*u)
        caption('lim',-741,-378,88,t,87.1,94.7,f='s')
        caption('x → ∞',-741,-301,34,t,87.2,94.7,f='s')
        caption('LIMIT',655,360,112,t,90.41,95.1,f='d',width=424)
    stroke(x,y,K,7)
    # The riding point uses the same tangent normal as the rail. No reset at bar 79.
    xx,yy=wave(t,idx)
    tangent=envelope(t,81.42,86.77,1.08)
    if 78.5<t<87:
        slope=178/143*cos(xx/143-.91*(t-79))
        with tr(xx,yy,degrees(atan(slope))*sm(78.6,79.8,t)):
            line(-462*tangent,0,462*tangent,0,R,4.8,tangent)
            txt('dy / dx',-268,-50,46,R,'s',o=tangent)
            cursor(0,-26*envelope(t,78.5,87,1.24),24)
    else:cursor(xx,yy,24)
    note_trail(t,642,363,415,82,envelope(t,80.3,85.62,.95))
    caption('sin x',-734,312,87,t,79.12,86.5,f='s')
    caption('TANGENT',626,-316,29,t,82.4,86.2)
    caption('SWITCH',0,-351,158,t,94.7,98.11,f='d',width=782)
    caption('AC',-610,-335,170,t,97.98,100.84,f='a')
    caption('DC',639,304,177,t,99.81,103.85,f='a')
def eye(t):
    # The rails bend into upper and lower lids. The iris expands into a clock.
    q=t-103
    u=sm(0,2.29,q);blink=1-.984*exp(-((q-3.99)/.34)**2)
    face=sm(6,9.34,q)
    r=mix(24,205,u)+face*135
    w=620+480*(1-u)+face*1880
    height=(338*u+face*1320)*blink
    P=sk.Path().moveTo(-w,0).cubicTo(-.42*w,-height*1.34,.4*w,-height*1.34,w,0).cubicTo(.44*w,height*1.34,-.38*w,height*1.34,-w,0).close()
    with tr():
        C.clipPath(P,doAntiAlias=True)
        bg(rgb(W,K,face))
        iris(q,r,face)
    path(P,K,7)
    if q<8.7:
        for z in [-1,1]:line(z*w,0,z*1130,0,K,7,sm(1.84,.64,q))
        for j in range(-10,11):
            x=w*.078*j
            y=-height*(1-(x/w)**2*.83)
            line(x,y,x*1.047,y-53*u*blink,K,6,(1-face)*u)
        glint(0,0,24*(1-sm(1.8,3,q)),R)
    caption('DC',639,304,177,t,99.81,103.85,f='a')
def iris(q,r,face):
    spin=sm(6,9.4,q)
    disc(0,0,r,R)
    if face<1:
        with tr():
            clipdisc(0,0,r)
            a=np.linspace(0,5*pi,112)
            ra=r*(.14+.94*a/(5*pi))
            for j in range(11):
                phi=a*.51+j*tau/11+q*.68
                stroke(ra*np.cos(phi),ra*np.sin(phi),K,9,(1-face))
        disc(0,0,r*.39*(1-face),K)
        disc(-38,-51,20*sm(0,2,q)*(1-face),W)
    if face:
        disc(0,0,r*.94*face,K)
    ticks(0,0,r*.98,120,K,q*.14*(1-spin),24,2)
    if face>.05:
        dial(q+103,r,face)
def dial(t,r,op):
    q=t-111
    twist=1-2*sm(4.46,5.87,q)
    for i in range(12):
        with tr(0,0,30*i-18*(1-op)):
            txt(str(i or 12),0,-r*.79,35,W,'p',o=op)
    for j in range(2):
        a=(q*132 if j else q*19)-sm(4.3,6.25,q)*(2*q-10)*(132 if j else 19)
        with tr(0,0,a):
            poly([(-6,34),(0,-r*(.58+j*.27)),(6,34)],W,0,op)
    disc(0,0,15,R,0,op)
    size=89*abs(twist)
    if size>.1:txt('A.D.' if twist>0 else 'B.C.',0,95,size,W,'b',258,o=op*sm(8.6,7,q))
def vertigo(q):
    # The iris opens out into a field of broad spiral arms. An eyelid
    # interrupts it on beat 107, then the same ring takes the clock markings.
    u=envelope(q,.65,7.87,1.63)
    if u<.002:return
    with tr(0,0,0,u):
        disc(0,0,1321,R)
        a=np.linspace(0,1,179)
        r=33+1371*a
        angle=4.84*a+.75*q+1.2*sm(3.56,4.26,q)
        for j in range(9):
            theta=angle+j*tau/9
            phi=theta+.328
            poly(coord(r*np.cos(theta),r*np.sin(theta))+
                 coord(r*np.cos(phi),r*np.sin(phi))[::-1],K)
        ticks(0,0,488,96,W,.21*q,34,3,u*.8)
        # Make the edge legible against the alternating ink.
        disc(0,0,403,W)
        disc(0,0,403,K,9)
        disc(0,0,411,W,4)
        for side in (-1,1):
            with tr(side*778,0,side*90,sm(6.08,4.37,q)):
                box(-374,-92,748,184,K)
                txt('DIZZY',0,0,138,W,'d',633)

def electric(t):
    q=t-103
    bg(W if q<8.99 else K)
    if q<9.34:
        vertigo(q)
        with cam(t,(103,0,0,0,1),(105.44,0,0,-6,1.04),(107,0,0,0,.98),
                  (109.76,0,0,8,1.54),(112.34,0,0,0,1)):
            eye(t)
    else:
        iris(q,340,1)
    if q>7.4:
        u=sm(7.4,9.8,q)
        for j in range(3):
            wheel(t,371+49*j,u,[W,W,R][j],(-1)**j)
        for z in [-1,1]:
            with tr(z*717,0,z*90):
                caption('TIME',0,0,144,t,111.37,118.74,W,'d',633)
    if t>=117.43:
        # The split dial is the entrance gate to a binary orbit.
        w=sm(117.43,120.42,t)
        disc(0,0,565*w,K)
        with tr():
            clipdisc(0,0,565*w)
            binary(t)
        if w==1:binary(t,outer=True)
def binary(t,outer=False):
    q=t-119
    a=series(140)
    if outer:bg(K)
    for z in [-1,1]:
        d=sm(-1.53,2.47,q)*(1-sm(2.43,7.0,q))
        x=z*d*356
        for j in range(12):
            m=sm(3,7,q)
            r=249+58*np.sin(5*a+z*q*.54+j*.17+.75*m*np.sin(2*a))+j*7+80*m
            phi=a+z*.06*t
            stroke(x+r*np.cos(phi),r*np.sin(phi),R if z>0 else W,2.7,.91,True)
        cursor(x,0,26,R if z>0 else W)
    if q>6:
        disc(0,0,189*sm(6,7,q),W)


def planet(t):
    u=sm(153,159,t)
    return -336*u,12*u,288+55*u
def orbits(t):
    """Bank through polar filigree. The near orbit is the plate for specimen one."""
    q=t-127
    u=sm(-1,1.52,q)
    base=rgb(K,W,u)
    bg(base)
    if q<1.52:
        with tr(0,0,0,1+u*1.71):
            binary(126)
            disc(0,0,189+242*u,W)
    tilt=interp(q,(-1,0),(2,.49),(6,1.06),(10,-.4),(14,-.99),(18,.43),(21,-.46),(26,0))
    centre=interp(q,(-1,0),(2,-301),(6,73),(10,319),(14,-98),(17,-390),(21,375),(26,0),(32,-336))
    with tr(centre,0,4*sin(q*.35),1):
        orbit_world(q,u*sm(30.7,24.28,q))
        for i in range(3):
            # plane of satellites passes the camera with the same velocity on the downbeat
            h=((q/8+i/3)%1)
            s=85+1380*h**2.7
            op=sin(pi*h)**.55*u*sm(31.7,26,q)
            oval(0,0,s,s*(1-.44*abs(tilt)),K,2.3,op)
            for j in range(16):
                phi=j*pi/8+q*.19+i
                p,r=pol(s,phi)
                disc(p,r*(1-.44*abs(tilt)),4+h**3*39,R if j%3==0 else K,0,op)
        d=u*sm(4,3,q)+envelope(q,7.8,12.2,.85)+envelope(q,15.25,24,.95)
        if d:
            disc(0,0,224+37*d,W,0,d)
            disc(0,0,240,K,2.6,d)
            arc(0,0,251,t*64,74,R,7,d)
            for j in range(6):
                ang=j*tau/6+t*.49
                disc(*pol(240,ang),10,K,0,d)
        if q<15:
            caption('IF',0,-80,99,q,-.72,3.92,K,'a',168)
            caption('THEN',0,-80,91,q,7.87,11.87,K,'a',357)
            for j in [0,8]:
                caption('I CAN',0,58,121,q,j+.16,j+3.86,K,'d',327)
                for k in range(2):star(0,162,32*envelope(q,j+k*2,j+2+k*2,.59),R,9,.23,t)
        elif q<24:
            for j in [-1,1]:
                oval(70*j,-54,19,44,K,0,envelope(q,15.66,19.4,.72))
            arc(0,0,127,29,122,K,16,envelope(q,15.7,19.9,.8))
            u2=envelope(q,19.35,23.85,.9)
            with tr(0,0,-120+120*u2,u2):
                poly([(-69,-114),(127,0),(-69,114)],R)
    # The word itself becomes the moving edge of the orbital plane.
    for j in [0,8]:
        v=q-j
        if 3.17<v<8.2:
            k=envelope(v,3.17,8.2,.97)
            with tr(0,(1-k)*(490 if v<5 else -490),(-7 if j==0 else 7)+5*sin(q*.57),1,k):
                box(-1230,-156,2460,312,K)
                if j==0:
                    phase=sm(4.21,5.6,q)
                    for i,c in enumerate('STIMULATIONS'):
                        add=i in (1,11)
                        x=mix((i-int(i>0)-4.5)*155,(i-5.5)*141,phase)
                        y=(1-phase)*(384 if i==1 else -384) if add else 0
                        txt(c,x,y,228,R if add else W,'d',width=70 if c=='I' else 121,o=phase if add else 1)
                else:txt('SATISFACTION',0,0,224,W,'d',1642)
    note_trail(t,0,419,1188,87,envelope(q,1,14.69,1.2)*.89)
    caption('you',445,-26,240,q,15.61,19.63,K,'b',563,ang=-8)
    caption('EXECUTE',-442,-9,212,q,19.59,23.54,K,'d',739)
    if q>22:
        k=sm(22,25,q)
        xx,yy,r=planet(t)
        with tr(xx,yy):
            for z in [-1,1]:
                for j in range(11):
                    v=sm(26.07,32,q)
                    with tr(0,0,(1-v)*(q*7+3*j)*z):
                        oval(0,0,mix(872-25*j,r+j*2,v),mix(138+11*j,r+j*2,v),K if z<0 else R,2.4,k*(1-v*.91))
            disc(0,0,r,K,2,sm(26,32,q))
            caption('WE',0,-24,119,q,23.48,29.39,K,'a')
            for z in [-1,1]:
                a=sm(23.41,25,q)*sm(31,28,q)
                disc(z*(417-335*sm(23.51,26.88,q)),103,33*a,R if z==1 else K)
            if t>156:
                with tr(0,0,0,sm(156,161,t)*.87):
                    with tr(0,0,-25):eggplant(0)
