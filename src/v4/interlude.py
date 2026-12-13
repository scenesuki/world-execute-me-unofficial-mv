"""The same subject changes its profile, time, and direction of influence."""
from movement import *

def sm_array(a,b,v):
    u=np.clip((v-a)/(b-a),0,1)
    return u*u*(3-2*u)

@lru_cache(64)
def spline(start,*arcs):
    t=np.linspace(0,1,31)[:,None]
    basis=np.hstack(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3))
    points=[start]
    for arc in arcs:
        cubic=np.array([*points[-1],*arc]).reshape(4,2)
        points.extend((basis@cubic)[1:])
    return np.array(points)

# Curves run from the crown to the point of the chin. Matching anatomic
# landmarks on the two halves prevents a second mouth during the turn.
F_FRONT=spline((-15,-317),
    (138,-317,222,-243,233,-147),(235,-124,242,-115,241,-102),
    (240,-92,232,-85,234,-76),(236,-52,251,-21,274,-8),
    (285,0,281,11,269,15),(257,19,244,21,244,30),
    (243,39,252,44,259,49),(266,56,258,59,247,62),
    (256,64,258,70,253,77),(248,84,228,85,226,99),
    (224,112,239,130,227,148),(217,163,208,167,186,167))
F_BACK=spline((-15,-317),
    (-181,-317,-252,-204,-246,-65),(-238,31,-162,74,-38,92),
    (31,102,131,167,186,167))
M_FRONT=spline((-19,-325),
    (100,-325,192,-276,220,-182),(233,-138,237,-127,247,-112),
    (260,-94,243,-92,243,-76),(245,-61,274,-26,293,4),
    (302,19,299,25,284,27),(274,30,256,28,258,39),
    (259,49,263,56,268,63),(270,68,265,71,255,73),
    (267,77,267,87,254,93),(244,97,242,103,246,112),
    (253,126,260,143,257,168),(253,194,249,199,201,199))
M_BACK=spline((-19,-325),
    (-184,-325,-254,-221,-253,-87),(-252,14,-171,58,-92,79),
    (-46,97,-21,138,17,146),(98,167,151,199,201,199))

def turn_surface(q,phase,x,y,z):
    # The neck, hair and face share one continuous displacement field.
    a=pi*sm_array(0,.88,phase+.095*y/357-.008)+.062*sin(q*1.4)
    spread=sin(pi*phase)**2
    dx=215*np.sin(.025*y+q*2.17)*spread
    return (x*np.cos(a)-z*np.sin(a)+dx,y*(1+.38*spread),
            z*np.cos(a)+x*np.sin(a))

def face_mesh(q,phase,count=111):
    u=np.linspace(0,1,count)
    def profile(front,back):
        y=mix(front[0,1],front[-1,1],u)
        return np.stack((y,np.interp(y,front[:,1],front[:,0]),
                           np.interp(y,back[:,1],back[:,0])))
    y,front,rear=mix(profile(F_FRONT,F_BACK),profile(M_FRONT,M_BACK),phase)
    a=np.linspace(0,tau,101)
    center=((rear+front)*.5)[:,None]
    radius=((front-rear)*.5)[:,None]
    x=center+radius*np.cos(a)
    width=mix(183,204,phase)*np.sqrt(np.maximum(0,1-(2*u-1)**2))
    z=width[:,None]*np.sin(a)
    xx,yy,zz=turn_surface(q,phase,x,y[:,None],z)
    return xx,yy+.14*zz,zz

def sweep(q,phase,outer,inner,col,light,count,depth=0,wind=0):
    # Two cubic boundaries sweep out an engraved lock of hair or a neck.
    b=np.linspace(0,1,count+2)[:,None]
    x,y=mix(outer.T[:,None,:],inner.T[:,None,:],b)
    if wind:
        x+=wind*np.sin(.014*y+q*1.54)*sm_array(-112,340,y)
    x,y,_=turn_surface(q,phase,x,y,depth)
    poly(coord(np.r_[x[0],x[-1,::-1]],np.r_[y[0],y[-1,::-1]]),col)
    strands(x[1:-1],y[1:-1],light,2 if count>10 else 1.6,.85)

def neckline(q,phase,inkcol,paper,mini):
    n=9 if mini else 29
    outer=mix(spline((-137,5),(-40,191,-69,281,-247,360)),
              spline((-201,9),(-146,148,-116,278,-291,345)),phase)
    inner=mix(spline((-137,5),(294,33,21,211,153,310)),
              spline((-201,9),(309,19,43,206,196,322)),phase)
    # Neck contours terminate on an oblique section under the chin.
    sweep(q,phase,outer,inner,inkcol,paper,n,22)

def locks(q,phase,mini,inkcol,paper):
    # In the turn the long locks retract into the short swept-back cut.
    u=sm(.13,.87,phase)
    def lock(f1,f2,m1,m2,n,wind=0):
        sweep(q,phase,mix(f1,m1,u),mix(f2,m2,u),inkcol,paper,
              max(3,n//3) if mini else n,-166,wind*(1-u))
    lock(spline((182,-236),(78,-440,-270,-359,-293,-101),
                (-308,87,-159,167,-423,259)),
         spline((182,-236),(4,-190,-59,-71,-65,33),
                (-77,155,-111,321,-423,259)),
         spline((177,-229),(61,-389,-230,-331,-269,-156),
                (-300,-71,-244,60,-169,108)),
         spline((177,-229),(99,-187,-17,-156,-97,-91),
                (-146,-56,-129,81,-169,108)),28,25)
    lock(spline((123,-248),(-42,-307,-294,-182,-218,63),
                (-164,241,-193,294,-329,361)),
         spline((123,-248),(0,-183,-42,-122,-8,38),
                (34,247,-94,345,-329,361)),
         spline((109,-261),(-92,-326,-283,-213,-258,-84),
                (-247,-31,-195,47,-164,62)),
         spline((109,-261),(61,-172,-37,-98,-87,-67),
                (-134,-36,-140,7,-164,62)),19,27)
    lock(spline((179,-244),(129,-349,-157,-254,-110,-32),
                (-84,91,29,214,-165,302)),
         spline((179,-244),(121,-108,-71,-95,-43,6),
                (-16,128,52,231,-165,302)),
         spline((167,-253),(58,-280,-147,-225,-130,-109),
                (-122,-57,-86,-31,-94,33)),
         spline((167,-253),(83,-125,-87,-160,-73,-84),
                (-65,-39,-76,-11,-94,33)),13,10)
    lock(spline((-264,-179),(-125,-442,155,-387,198,-268),(218,-237,223,-205,218,-193)),
         spline((-264,-179),(-140,-218,106,-326,185,-231),(200,-214,210,-205,218,-193)),
         spline((-224,-209),(-101,-350,76,-325,156,-365),(233,-328,231,-258,191,-222)),
         spline((-224,-209),(-121,-202,42,-152,126,-219),(161,-244,182,-230,191,-222)),15)
    lock(spline((37,-321),(175,-402,231,-287,219,-184)),
         spline((37,-321),(157,-323,185,-273,219,-184)),
         spline((-175,-240),(-16,-268,196,-253,252,-297)),
         spline((-175,-240),(77,-146,225,-156,252,-297)),8)
    lock(spline((107,-307),(223,-283,119,-126,24,-127)),
         spline((107,-307),(254,-289,147,-133,24,-127)),
         spline((-148,-303),(-13,-380,109,-335,161,-377)),
         spline((-148,-303),(-39,-306,132,-299,161,-377)),4)
    lock(spline((156,-271),(138,-161,-24,-129,50,52)),
         spline((156,-271),(213,-167,2,-128,50,52)),
         spline((196,-245),(37,-216,-84,-229,-88,-3)),
         spline((196,-245),(143,-168,-51,-188,-88,-3)),6)

def likeness(q,phase,mini=False,inkcol=K,paper=W):
    neckline(q,phase,inkcol,paper,mini)
    x,y,z=face_mesh(q,phase,65 if mini else 125)
    # Keep the profile intact as the sections go edge-on.
    rows=np.arange(len(x))
    left,right=x.argmin(1),x.argmax(1)
    xx=np.r_[x[rows,left],x[rows,right][::-1]]
    yy=np.r_[y[rows,left],y[rows,right][::-1]]
    poly(coord(xx,yy),inkcol)
    for j in rows:
        pts=coord(x[j],y[j])
        accent=.423<j/len(x)<.452 and not mini
        poly(pts,R if accent else inkcol)
        poly(pts,paper,1.44 if not mini else 2.1,.71,True)
    for j in range(55,99,6):
        stroke(x[:,j],y[:,j],paper,1.18,.21)
    locks(q,phase,mini,inkcol,paper)
    if not mini and phase<.36:
        weight=sm(.36,.04,phase)
        x,y,_=turn_surface(q,phase,17,29,-116)
        with tr(x,y,6*sin(q*1.62),weight):
            line(0,0,0,86,paper,3.2)
            disc(0,0,7,paper)
            disc(0,86,16,paper,2)
            disc(0,86,10,R)

def emblem(p):
    # The rod of Venus unfolds and turns into the arrow of Mars.
    with tr(0,0,-135*p):
        disc(0,0,212,K,29)
        for i in (-1,1):disc(0,0,212+24*i,K,2.5)
        line(0,211,0,492,K,42)
        for s in (-1,1):
            x=s*(102-11*p)
            y=391-8*p
            line(x,y,0,391+101*p,K,42)

def identity(t):
    q=t-191
    u=sm(5.1,6.48,q)
    burst=sin(pi*u)**2
    entry=sm(.26,2.32,q)
    bg(R if entry<1 else W)
    if entry<1:
        # Converging ruled planes pass each other at opposite velocities.
        for j in range(15):
            with tr(0,75*j-534):
                w=2290*sm(.17*(j%3),.66+.17*(j%3),entry)
                box(-1145 if j%2 else 1145-w,-39,w,79,W)
        # The headline is pressed into the latitude stack before the turn.
        shrink=sm(1.07,2.32,q)
        with tr(0,0,-9*(1-shrink),1+.55*entry,(1+.55*entry)*(1-shrink)):
            word('SWITCH',0,0,1532,340,5*q,K,delay=.068)
    if q<1.22:return
    s=sm(1.22,2.97,q)
    side=1-2*u
    zoom=sm(7.28,8.81,q)
    with tr(0,-48*zoom,0,1+zoom*1.21):
        # The two images share one interpolated pivot, then exchange sides.
        with tr(407*side,(-82+169*u)*s,0,max(.001,s*.85)):
            emblem(u)
            txt('F' if u<.5 else 'M',0,0,78,K,'s',o=(1-burst)*sm(.23,.01,zoom))
        x=(-395-13*u)*side
        with tr(x*(1-zoom),0,(-6+8*u)*(1-zoom),1.18*s):
            likeness(q,u)
        if burst:
            for j in range(5):
                with tr(0,0,j*36+q*26):
                    oval(0,0,595*burst,102+13*j,R,3,burst)
        glint(0,0,21+94*zoom)
    if zoom:
        with tr():
            clipdisc(0,0,1190*zoom)
            dial(t)

def dial(t):
    # Sunlight through the equatorial plane casts moving striations across
    # a second hemisphere. One continuous shadow is the entire cut to PM.
    q=t-199
    day=sm(3.04,6.47,q)
    x=mix(415,-426,sm(1.43,5.49,q))
    y=-219*sin(pi*sm(-.4,6.88,q))+33
    shadow=mix(-1460,1260,day)
    tilt=8-21*sm(-1,6,q)
    for inverse in (False,True):
        if inverse and not day:continue
        with tr():
            if inverse:
                C.clipPath(sk.Path.Polygon([(-1360,-650),(shadow+194,-650),(shadow-194,650),(-1360,650)],True),doAntiAlias=True)
            ground,inkcol=(K,W) if inverse else (W,K)
            bg(ground)
            with tr(0,0,tilt):
                a=np.linspace(-1420,1420,252)[None,:]
                d=np.linspace(0,1,62)[:,None]
                yy=48+740*d**1.67+146*np.exp(-((a-x*.63)/488)**2)*(1-d)*np.cos(d*11+.53*q)
                xx=a+87*np.sin(.013*a+q)*d
                strands(xx,yy,inkcol,1.8)
                with tr(x,y,0,.92+.08*sin(.61*q)):
                    if inverse:
                        disc(0,0,277,W)
                        disc(114+21*sin(q),-76,283,K)
                        disc(0,0,278,W,2)
                    else:
                        disc(0,0,278,R)
                        ticks(0,0,299,96,K,.029*q,35,2.5)
                    for j in range(10):
                        yy=-21+24*j
                        dx=sqrt(278**2-yy**2)
                        line(-dx,yy,dx,yy,ground,3+1.55*j)
                # The sun's reflected line becomes the first taut string.
                for i in range(22):
                    a=np.linspace(-1,1,99)
                    w=10+i*16
                    stroke(x+a*w,187+i*17+6*np.sin(13*a+q*6+i),R,2.8,(1-i/24)*.87)
            with tr(518 if inverse else -518,73):
                box(-295,-113,590,220,ground,0,.96)
                txt('PM' if inverse else 'AM',0,0,159,inkcol,'b',width=538)
                line(-279,128,279,128,inkcol,2)
                for j in range(13):line(-277+j*46,128,-277+j*46,141+9*(j%3==0),inkcol,2)
    if q>6:
        v=sm(6,8,q)
        with tr():
            clip(-970,-541,1940,1087*v)
            tensions(t)

def tether(q):
    # The same movement travels down the cord with a phase delay. As the
    # direction reverses the pulling end leads by the same delay in reverse.
    u=sm(4.92,6.73,q)
    d=1-2*u
    a=sin(q*2.02-.87*(1-d));b=sin(q*2.02-.87*(1+d))
    return u,(-387-55*a,-198+79*a),(387+49*b,198-79*b)

def torus(q,theta,col,phase=0,flatten=1):
    # A twisted, double-sided band sampled on a Möbius strip.
    v=np.linspace(-1,1,32)[:,None]
    a=np.linspace(0,tau,153)
    t=a+phase
    width=97*v
    r=194+width*np.cos(1.5*t+q*.62)
    x=r*np.cos(t)
    y=r*np.sin(t)
    z=width*np.sin(1.5*t+q*.62)+71*np.cos(2*t+q*.84)
    p,depth=proj(x.ravel(),y.ravel(),z.ravel(),theta,.56*sin(.84*q),868)
    pts=p.reshape(len(v),-1,2)
    strands(pts[:,:,0],pts[:,:,1]*flatten,col,2.64)
    for j in [0,-1]:
        poly(coord(pts[j,:,0],pts[j,:,1]*flatten),col,5.4)

def tensions(t):
    q=t-207
    bg(K)
    u,left,right=tether(q)
    d=1-2*u
    stretch=sin(pi*u)
    # Tension narrows one end of the bundle while the other end loosens.
    with tr(0,0,180*u+5*sin(q*.3),1+.43*stretch):
        for i,(p,k,sign) in enumerate(((left,W,-1),(right,R,1))):
            x,y=p
            lead=(1-sign*d)/2
            x0=x+sign*440
            y0=y+sign*470
            braid(q*.83,(x0,y0),p,15,80*(1-lead),.65,k)
            amount=.79+lead*.41
            with tr(x,y,30*sign,amount):
                torus(q,.86*sin(q*.52+sign),k,sign*.57,.68+.32*lead)

        a=np.linspace(0,1,173)[None,:]
        v=np.linspace(-1,1,25)[:,None]
        x=mix(left[0],right[0],a)+np.sin(pi*a)*45*v
        y=mix(left[1],right[1],a)+v*108*np.cos(pi*a+q*.81)
        y+=np.sin(pi*a)*(57+124*stretch)*np.sin(7*a+q*d+v)
        for xx,yy,k in [(x[:13],y[:13],R),(x[13:],y[13:],W)]:
            strands(xx,yy,k,2.55)
        # The pressure moves from the leading side to the following side.
        # Integrate the reversing speed to keep every pulse on its strand.
        v=ramp(4.92,6.73,q)
        elapsed=q-2*((6.73-4.92)*(v**3-.5*v**4)+max(q-6.73,0))
        for j in range(5):
            idx=round(172*((elapsed*.47+j*.2)%1))
            disc(x[11,idx],y[11,idx],9,W)
    for p,k,sign in ((left,W,-1),(right,R,1)):
        phi=radians(180*u+5*sin(q*.3))
        x,y=p
        with tr(x*cos(phi)-y*sin(phi),x*sin(phi)+y*cos(phi)):
            disc(0,0,61,K,0,1-stretch)
            txt('S' if sign*d<0 else 'M',0,0,69,k,'b',o=1-stretch)
    if q>7.04:
        trance(t,sm(7.04,8.8,q))

def heartbeat(xs,r,j):
    # A two-beat excursion with a smaller kick on every downbeat.
    a=.008*xs+.028*j
    return (-(82+29*S.held)*np.cos(a-pi*r)*np.cos(.0027*xs)
            -(9+12*S.note)*np.cos(1.5*a-tau*r))

def trace(xs,t,z,j):
    r=t-223
    lock=sm(.24,3.86,r)
    p=.008*xs+1.93*r+.017*j+(1-lock)*1.5*z
    free=(117+69*S.held)*np.sin(p)*np.cos(xs*.0027+.52*t)+32*np.sin(2*p+z)
    gap=167-64*lock
    return z*gap+mix(free,heartbeat(xs,r,j),lock)

def trance(t,fill):
    q=t-215
    if fill<1:
        with tr():
            k=1685*fill
            with tr(0,0,31):
                clip(-1310,-k,2620,2*k)
                with tr(0,0,-31):trance(t,1)
        return
    bg(K)
    e=sm(3.92,7.91,q)
    a=np.linspace(-pi,pi,236)
    for i in range(42):
        z=1 if i%2 else -1
        phase=q*.56+i*.138
        r=102+i*29+68*np.sin(3*a-q*.62+i*.09)
        p=r*np.cos(a+phase)
        d=r*np.sin(a+phase)
        xyz,depth=proj(p,d,182*np.sin(5*a+phase),sin(q*.75),.36*sin(i*.23+q),1830)
        xs=np.linspace(-1130,1130,len(a))
        x=mix(xyz[:,0],xs,e)
        y=mix(xyz[:,1],trace(xs,t,z,i//2),e)
        stroke(x,y,R if z>0 else W,3.2,.99-i*.013)

def interlude(t):
    if t<199.81:identity(t)
    elif t<207:dial(t)
    elif t<215.8:tensions(t)
    elif t<223:trance(t,1)
    else:duet(t)


PULSE_CENTER=133

def pulse_pair(t):
    # Once locked, both channels share a single moving sample. Each marker
    # stays attached to the central vertex as the traces bend into two arcs.
    r=t-223
    curl=sm(7.24,11.31,r)
    settle=sm(14.44,13.48,r)
    kick=(.84*exp(-2.7*(1-cos(tau*r)))+.16*S.note)*settle
    size=sm(0,.83,r)*(32+14*kick)
    a=np.linspace(-pi/2,pi/2,2*PULSE_CENTER+1)[None,:]
    xs=a*(2260/pi)
    j=np.arange(21)[:,None]
    rho=304+17*kick+j*(3.8+1.04*np.sin(6*a-.94*r+.13*j))
    # Both halves meet exactly at the poles. The markers keep equal height
    # on opposite sides of the circle even while the radius is pulsing.
    lift=.69*heartbeat(0,r,0)*settle
    theta=a+asin(lift/rho[0,PULSE_CENTER])*np.cos(a)
    ring_x,ring_y=rho*np.cos(theta),rho*np.sin(theta)
    for z in (-1,1):
        xx=mix(xs,z*ring_x,curl)
        yy=mix(trace(xs,t,z,j),ring_y,curl)
        yield z,xx,yy,size

def signal(t):
    r=t-223
    markers=[]
    fade=sm(15.92,13.72,r)
    for z,xx,yy,size in pulse_pair(t):
        c=R if z>0 else W
        for j in range(len(xx)):
            stroke(xx[j],yy[j],c,3.2,(.99-j*.026)*fade)
        if r<7.24:
            for age,power,note in recent(36):
                pos=z*(age*2-1)*932
                y=trace(pos,t,z,0)
                disc(pos,y,(5+power*9)*sm(7.2,4.4,r)*sm(0,1,r),c,0,1-age)
        markers.append((xx[0,PULSE_CENTER],yy[0,PULSE_CENTER],size,c))
    if r>9.41:
        k=sm(9.43,12,r)
        op=envelope(r,9.41,15,.83)
        arc(0,0,440,-90,360*k,W,6,sm(15.25,13.3,r))
        txt(str(int(100*k))+'%',0,0,106*sm(9.41,10.24,r),W,'b',o=op)
    for x,y,size,c in markers:
        disc(x,y,size*1.16,K)
        disc(x,y,size,c)
        disc(x,y,size*1.56,c,2.6,sm(14.46,13.45,r)*sm(0,.83,r))
    glyphring('VIBRATIONS',389,-22+5*sin(r),7,36,W,envelope(r,3.64,8.15,1))

# The first pulse leaves, then five increasingly incomplete reconstructions.
ECHOES=(0.,3.14,5.1,7.02,9.19,11.04)

def alone(t):
    r=t-239
    bg(W)
    x=-304-184*sm(2.2,9.1,r)+488*sm(12.28,16,r)
    y=0
    if r<2.52:
        k=sm(0,2.46,r)
        xx=304+857*k
        yy=-294*sin(k*pi*.86)
        if r>0:
            a=np.linspace(0,k,101)
            stroke(304+857*a,-294*np.sin(a*pi*.86),R,4,sm(2.5,.86,r))
        disc(xx,yy,32,R)
        txt('you',xx,yy+84,44,R,'b',o=envelope(r,-1.16,1.86,.84))
    if r<12:
        line(-1460,0,1510,0,K,1.5,sm(12,7,r)*.34)
    for n,start in enumerate(ECHOES[1:],1):
        d=r-start
        if not 0<=d<2.49:continue
        amp=envelope(d,0,2.48,.56)
        p=sm(0,1.42,d)
        if n==3:p=sin(pi*ramp(0,2.48,d))
        a=np.linspace(0,1,161)
        xx=mix(x,312+102*sin(n*1.65),a)
        for j in range(11):
            k=1-.134*n
            yy=142*k*np.sin(13*a-4*d+.063*j)*np.exp(-((a-p)*4)**2)*np.sin(pi*a)
            stroke(xx,yy,R if n<3 else K,2,(1-j*.065)*k*amp)
        if n<=3:
            disc(xx[-1],0,25-4*n,R,2,amp*.84)
            disc(xx[-1],0,76-11*n,R,1.3,amp*.58)
    disc(x,y,32-23*sm(0,10,r),K)
    txt('me',x,85-26*sm(0,10,r),54-14*sm(0,10,r),K,'b',o=sm(-.84,.17,r))
    for j,c in enumerate('ISOLATION'):
        txt(c,(j-4)*(111+84*sm(11,16,r)),334,28,K,'m',o=envelope(r,10.75,15.75,.95))

def duet(t):
    if t<237.46:
        bg(K)
        signal(t)
    elif t<239:
        bg(K)
        signal(t)
        # A white front starts at the departing point and passes across me.
        a=sm(237.46,239,t)
        with tr():
            clip(960-1920*a,-544,1921*a,1089)
            alone(t)
    else:alone(t)
