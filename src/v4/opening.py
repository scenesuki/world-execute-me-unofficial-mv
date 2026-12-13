"""Opening: relay contact, circuit traces, exploded memory, meridians, torus."""
from drawing import *
from camera import *
from spatial import Lens,note_trail
from score import recent
from movement import strands
def launch(t):
    bg()
    if t<31.92:machine(t)
    else:universe(t)
    if t<4.73:
        amp=sm(3.32,2.54,t)
        for col,st in [(W,17),(K,0)]:
            txt('POWER',-348,-315+110*(1-amp),203,col,'d',940,st,amp)
        caption('M I L I',-712,385,37,t,-1.9,3.83,K,'m')
        amp=envelope(t,1.38,4.44,.78)
        for col,st in [(W,17),(R,0)]:
            txt('ON',596,327,145,col,'a',0,st,amp)
def plug(t):
    # Two bundles of sinusoidal traces terminate at a pair of contacts.
    # The voltage spike flows out along the same strands into the circuit.
    close=sm(-.47,2.27,t)
    spark=out(2.24,4.89,t)
    h=np.linspace(-1,1,37)[:,None]
    v=np.linspace(0,1,165)[None,:]
    for s in (-1,1):
        x=219+min(s,0)*(1-close)*672
        d=1720 if s<0 else 1280
        xx=x+s*(d*v+22*h*(1-v))
        total=np.sin(pi*v)**.6
        yy=142*np.sin(v*11+h*3.48-t*2*s)*total+59*h*(1-v)**3
        yy+=47*np.sin(v*19+t*1.6)*total
        amp=sm(5.65,3.61,t)
        strands(xx,yy,K,2.64,amp)
        strands(xx[::8],yy[::8],R,4.37,amp*(1 if s<0 else spark))
        line(x,-95,x,95,K,14)
        for j in range(0,37,6):
            idx=round((1-(.51*t+j*.062)%1 if s<0 else spark)*164)
            disc(xx[j,idx],yy[j,idx],7,R,0,amp)
        if s<0:disc(x+41,0,24,R)
        else:
            line(x,0,x+d,0,K,7)
            for j in range(7):
                arc(x,0,85+j*15,-67,134,K,2.7,1-close)
    if spark>0:
        for j in range(6):
            arc(219,0,(174+j*27)*spark,21*j+t*104,292,R,4+j,sm(3.61,2.46,t))
        line(219,0,219+1594*spark,0,R,10)
        glint(219+1594*spark,0,23)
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
                for name,w,hgt,f,a,b in [('me = ( x, y, z )',1128,94,'m',15.74,20.27),
                                         ('INITIALIZATION',1466,151,'d',20.03,23.36)]:
                    if not a<t<b:continue
                    for j,c in enumerate(name):
                        if c==' ':continue
                        v=envelope(t-j*.035,a,b-.49,.54)
                        y=(1-v)*(-1)**j*397+31*sin(t+j*.61)
                        with tr(w*((j+.5)/len(name)-.5),y,14*cos(t+j*.61),v):
                            for col,st in [(W,19),(K if c!='=' else R,0)]:
                                txt(c,0,0,hgt*(.43 if c in ',=' else 1),col,f,
                                    w/len(name)*(.48 if c in 'I,()' else .83),st)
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
        for j in range(11):
            z=np.linspace(80,3500,130)
            phi=z*.0019+q*.51+tau*j/11
            r=739+121*np.sin(z*.006-q*2)
            paths.append((np.stack((r*np.cos(phi),r*np.sin(phi),z),1),W,2.2,u*.68))
        lens.paint(paths)
    if q>12.63:
        u=sm(12.63,16.6,q)*(1-sm(23.74,30.12,q))
        with tr(294*sin(pi*sm(13,27,q)),0,-10*q,(1.13+.49*sin(pi*sm(14,26,q)))*u):
            if u>.001:wire(q-13,433,W,R,n=158,thick=74+27*S.hit)
        if q>22.4:
            wheel(q,415*max(.002,u),sm(22.4,24,q)*u,W)
            cursor(0,0,21*sm(23.85,29.17,q))
