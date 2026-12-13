"""Opening: relay contact, circuit traces, exploded memory, meridians, torus."""
from drawing import *
from camera import *
from spatial import Lens,note_trail
from score import recent
def launch(t):
    bg()
    if t<31.92:machine(t)
    else:universe(t)
def plug(t):
    u=sm(-.47,2.62,t)
    d=-527+625*u
    x=np.linspace(-1520,d-107,132)
    y=104*np.sin((d-107-x)/104)*sin(pi*(.11+.52*u))
    stroke(x,y,K,23);stroke(x,y-3,W,3)
    socket(290,0,K)
    for sign in [-1,1]:
        box(d+29,43*sign-11,165,22,R)
        disc(d+169,43*sign,5,W)
    box(d-143,-93,189,186,K)
    for k in range(5):box(d-211+k*15,-39,8,78,K)
    with tr(d-49,0,16):
        poly([(-5,-48),(20,-48),(4,-8),(26,-8),(-17,48),(-4,7),(-27,7)],W)
    line(396,0,2300,0,K,8)
    spark=out(1.97,4.83,t)
    if spark>0:
        stroke(x,y,R,8,.88)
        star(285,0,192*envelope(t,2.12,3.14,.44),R,13,.26,t)
        line(396,0,396+1680*spark,0,R,8)
    caption('POWER',-357,-290,227,t,-1.9,3.35,K,'d',870,slide=-121)
    caption('M I L I',-682,368,37,t,-1.9,3.81,K,'m')
    caption('ON',624,266,127,t,1.48,4.5,R,'a')
def boards(t):
    # Red charge carried by one copper trace into the upper plate
    u=sm(2.91,6.49,t)
    v=sm(6.3,10.05,t)
    assembly=sm(9.85,13.04,t)
    pitch=70+49*(1-assembly)
    separation=sm(13.76,17.26,t)
    for j in range(5):
        z=(j-2)*pitch
        w=1-sm(14.21+j*.12,17.58+j*.09,t)
        with tr(0,z+separation*(j-2)*55,0,1,w+.0001):
            a=sm(5.37+j*.31,8.67+j*.31,t)
            if a>0 and w>.001:
                p=[(-392,0),(0,-138*a),(392,0),(0,138*a)]
                poly([(x,y+32*a) for x,y in p],K,0,a)
                poly(p,[W,K,W,R,W][j],0,a)
                poly(p,K,4,a,True)
                oval(0,0,139,51*a,K if j%2==0 else W,4,a)
                oval(0,0,100,36*a,R if j==2 else (K if j%2==0 else W),0,a)
                for s in [-1,1]:
                    oval(s*291,0,12,5,K if j%2==0 else W,0,a)
    if t<10.4:
        if t<6.64:line(-1820,0,2030,0,K,7,sm(6.64,4.56,t))
        for j in range(-8,9):
            y=j*56
            ends=78*sin(1.35*j)
            start=-1130+(abs(j)%3)*110
            pts=[(start,0),(-884+32*abs(j),0),(-616+24*abs(j),y),(-320+ends,y),
                 (-115+ends,y*.56),(75+ends,y*.56),(196+ends,y*.81),(1310,y*.81)]
            a=sm(3.16+abs(j)*.19,5.44+abs(j)*.14,t)
            with tr(0,0,0,1,a):
                op=a*sm(10.37,6.03,t)
                poly(pts,K,5,op)
                for x,yy in pts[2:-1:2]:disc(x,yy,9,K,0,op)
                # Individual notes run down the tracks after crossing the relay.
                for age,power,key in recent(29):
                    if round(key-68)%17-8!=j:continue
                    xx=mix(pts[2][0],pts[3][0],age)
                    disc(xx,y,12+9*power,R,0,op)
                    line(xx-46,y,xx,y,R,6,op)
                x,y1=pts[3]
                line(x,y1,x+205*a,y1*(1-.44*a),R,5,op)
        cap=sm(3.81,5.15,t)*sm(8.9,6.34,t)
        if cap:
            disc(0,0,261*cap,W)
            wheel(t,220*cap,cap,K)
            disc(0,0,135*cap,K)
            txt('ON',0,0,88*cap,W,'a',203*cap)
            glyphring('PROTECTION',336,t*17-106,10,44,K,cap)
    if v>0:
        for j in [-1,1]:line(j*291,-391,j*291,323,K,1.5,v*(1-separation))
    if t>6.91:
        y=-311+77*assembly
        glint(0,y*sm(6.91,9.32,t),33*sm(6.91,7.85,t)*(1-separation))
def machine(t):
    if t<17.91:
        with cam(t,(-.48,145,41,2,1.17),(1.36,0,0,0,1),(2.36,-264,86,-8,1.73),
                 (3.66,-1187,31,-12,1.54),(4.82,-1437,0,-6,1.13),
                 (6.14,-1530,0,-9,1.09),(9.5,-1916,0,-5,1.06),
                 (12.7,-1861,0,0,1),(17.91,-1500,0,0,1)):
            if t<9.8:plug(t)
            with tr(1500,0):
                if t>1:boards(t)
                note_trail(t,770,283,622,119,envelope(t,9,15.57,1.78))
                caption('new Object( )',770,-286,26,t,8.46,14.19,R)
                caption('OBJECT',795,-109,189,t,8.36,15.11,K,'d',658)
                caption('CREATION',795,96,189,t,9.33,15.4,K,'d',658)
    if t>=14:
        u=sm(14,17.83,t)
        v=sm(20.85,26.25,t)
        r=361
        for j in range(-10,11):
            a=j*pi/21
            xs=np.linspace(-1,1,109)
            ys=j*43+27*sin(t*2.47+j)*(1-v)
            x=xs*883
            # A strip of data rolls into a rotating latitude.
            phi=xs*pi+t*.41
            xx=mix(x,r*cos(a)*np.cos(phi),v)
            yy=mix(ys,r*sin(a)+52*cos(a)*np.sin(phi),v)
            stroke(xx,yy,K,1.95,u)
            if v<1:
                d=(t*.53+j*.21)%2-1
                idx=round((d+1)*54)
                box(xx[idx]-35,yy[idx]-8,67,16,R if j%3==0 else K,0,u*(1-v))
                txt('%02X'%((abs(j)*58+int(t*7))%256),xx[idx]+66,yy[idx],23,K,'m',o=u*(1-v))
            if v>.01:
                oval(0,0,abs(r*sin(a+t*.27)),361,K,1.75,v)
        if t<23.43:
            with tr(0,0,-5*sin((t-14)*.64)):
                h=envelope(t,15.23,23.4,1.1)
                box(-1190,-105*h,2380,210*h,K)
                caption('me = ( x, y, z )',0,0,92,t,15.74,20.27,W)
                caption('INITIALIZATION',0,0,149,t,20.03,23.11,W,'d',1371)
        if t>23:
            wheel(t,393,envelope(t,23.12,30,.96),K)
            p=sm(24,29.65,t)
            glint(418*cos(t*.95),418*sin(t*.95),25*p)
            s=sm(26.21,28.46,t)
            with tr(0,0,0,1+expin(29.48,32,t)*.71):
                box(-1150,-148*s,2300,296*s,W)
                word('SIMULATION',0,0,1743,240,(t-26.47)*1.18,K,'d',.089)
            if t>29.48:
                # Aperture in the second O becomes the tunnel
                rad=1430*sm(29.48,31.92,t)
                x=554*(1-sm(29.48,31.92,t))
                with tr():
                    clipdisc(x,0,rad)
                    universe(t)
                disc(x,0,rad,R,9)
def universe(t):
    bg(K)
    q=t-32
    if q<11.6:
        u=sm(7.12,11.6,q)
        for j in range(17):
            h=((j+q*1.81)/17)%1
            r=63+1226*h**3
            with tr(0,0,q*3+h*44):
                box(-r,-r*.68,2*r,1.36*r,R if j%5==2 else W,2+3*h,h*(1-u))
                for x in [-r,r]:
                    for y in [-.68*r,.68*r]:disc(x,y,h*7,W,0,1-u)
        a=envelope(q,-1.95,8.43,1.69)
        if a:
            with tr(0,0,0,.87+.14*sm(-1,4,q)+.21*sm(6,8.43,q)):
                box(-878,-140*a,1756,280*a,K)
                txt('world.execute(me);',0,0,145*a,W,'m',1540,o=a)
                txt('M I L I',0,-214,32,W,'m',o=a)
                line(-148,-168,148,-168,R,4,a)
    if 5.8<q<17.5:
        u=sm(5.8,9.8,q)*sm(17.5,13.25,q)
        xyz=rng(23).uniform([-1480,-880,0],[1480,880,3700],(752,3))
        xyz[:,2]=(xyz[:,2]-(q-6)*596)%3700
        lens=Lens((193*sin(q*.61),125*cos(q*.51),0),(0,0,1300),-.14*q,1280)
        lens.dust(xyz[:631],W,7,u)
        lens.dust(xyz[631:],R,13+6*S.note,u)
        # Flight between opposed rails of a moving coordinate system.
        paths=[]
        for j in range(-3,4):
            for s in (-1,1):
                z=np.linspace(0,3500,75)
                y=s*464+99*np.sin(.003*z+.5*j+q)
                x=j*239+135*np.cos(.002*z+.74*q)
                paths.append((np.stack((x,y,z),1),R if j==0 else W,2,u*.74))
        lens.paint(paths)
    if q>12.63:
        u=sm(12.63,16.6,q)*(1-sm(23.74,30.12,q))
        with tr(294*sin(pi*sm(13,27,q)),0,-10*q,(1.13+.49*sin(pi*sm(14,26,q)))*u):
            if u>.001:wire(q-13,433,W,R,n=158,thick=74+27*S.hit)
        if q>22.4:
            wheel(q,415*max(.002,u),sm(22.4,24,q)*u,W)
            cursor(0,0,21*sm(23.85,29.17,q))
