"""The orbit from the first refrain breaks, then all of it fits inside a call."""
from camera import *
from spatial import orbit_world,Lens
from rupture import motif

def shells(v,amount):
    # Independently curved rulings form a throat in space, viewed off axis.
    a=np.linspace(0,tau,121)
    lens=Lens((245*sin(.36*v),-126*cos(v*.31),-1130+510*sin(v*.48)),
              (0,0,190),.27*sin(v*.41))
    paths=[]
    for j in range(29):
        h=((v*.082+j/29)%1)
        z=2350-4110*h
        r=282+1250*(h-.45)**2
        angle=a+.123*v
        xyz=np.stack((r*np.cos(angle)+251*sin(5*h+v*.32),
                      r*np.sin(angle)+149*cos(6*h+v*.41),
                      z+101*np.sin(4*a+v+h*7)),1)
        paths.append((xyz,K if j%4 else W,2.1+4*h**3,amount*sin(pi*h)**.5))
    lens.paint(paths)

def refrain(v):
    lost=sm(2.85,16,v)
    op=sm(-.1,1.23,v)*sm(24.6,20.67,v)
    center=interp(v,(0,0),(2,338),(6,-50),(10,-356),(14,0),(18,435),(22,0))
    with tr(center,0,0,1+.29*sin(v*.72)):
        orbit_world(v,op,max(.001,lost))
    if v>4:
        shells(v,.69*sm(4,14,v)*sm(23,20,v))
    for j in (0,1):
        u=v-j*8
        if -.16<u<4.46:
            w=envelope(u,-.16,4.45,.79)
            side=2*j-1
            with tr(side*(567+312*(1-w)),0,-4*side,w):
                for s,text,h,width in [(-1,'THEN' if j else 'IF',186,548 if j else 313),(1,'I CAN',146,518)]:
                    with tr(-s*42*sin(u),s*117,side*s*6*sin(u)):
                        txt(text,0,0,h,K,'b' if s<0 else 'd',width,25)
                        txt(text,0,0,h,W if s<0 else R,'b' if s<0 else 'd',width)
        if 3.26<u<8.45:
            r=envelope(u,3.26,8.45,1.1)
            # The type comes through the rings, with a clean hold on the word.
            yaw=(1-2*j)*(.9*(1-r)+.13*cos(u*1.65))
            rot=(1-2*j)*(3.6+4.4*sin(v))
            with plane(0,122*(1-r),1140*(1-r),yaw,.03,rot):
                for i,c in enumerate('EXECUTION'):
                    a=sm(3.29+.048*i,4.13+.048*i,u)
                    b=sm(6.57+.067*i,7.76+.067*i,u)
                    bend=sin(v*1.47-i*.55)
                    dy=(1-a-b)*850*(-1)**i+98*bend
                    with tr((i-4)*184,dy,(a-b-1)*(i-4)*11-15*cos(v*1.47-i*.55)):
                        # The second call is torn away one baseline at a time.
                        for row in range(5 if j else 1):
                            drift=sm(5.42+.12*row,7.3+.09*row,u) if j else 0
                            with tr((row-2)*drift*141,0,drift*17*(row-2)):
                                if j:clip(-260,-206+row*83,520,84)
                                for col,st in [(K,25),(W if i!=4 else R,0)]:
                                    txt(c,0,0,305,col,'d',168 if c!='I' else 95,st,a*(1-b))
    if 15.56<v<23.86:
        a=envelope(v,15.56,23.86,1.12)
        u=sm(17.34,21.79,v)
        with tr(-353+293*u,0,0,a):
            # A missing 'you' exposes the empty parameter slot.
            disc(0,0,385,K)
            for j in range(13):
                d=sm(17.25+j*.14,19.8+j*.14,v)
                with tr(-d*(560+144*sin(j*3)),-171+j*28):
                    clip(-499,0,998,29)
                    txt('you',0,171-j*28,289,W,'b',623,o=1-d)
            txt('?',0,0,409,R,'b',o=sm(19,20.57,v))
        caption('execute( )',416,282,86,v,18.42,23.2,W,'m',708)

def tokens(v,u):
    # Reuse motifs from the actual film on a helix, rotated in three dimensions.
    lens=Lens((0,0,-1140-320*u),roll=-.36+.56*u)
    p=[]
    for j in range(18):
        a=tau*j/18+v*.27
        r=305 if j%2 else 514
        p.append([r*cos(a),r*.835*sin(a),125*sin(j*.78+v*.4)])
    pts=lens.camera(p)
    screen=lens.screen(pts)
    names=['2πr','∞','sin x','NaN','A.D.','lim','dy/dx','{}','∅']
    for i in np.argsort(-pts[:,2]):
        x,y=screen[i]
        with tr(x,y,14*sin(i+v),lens.focus/pts[i,2]):
            if i%2:txt(names[i//2],0,0,50,K,'s',maxw=123)
            else:
                disc(0,0,87,W)
                disc(0,0,87,K,3)
                with tr():
                    clipdisc(0,0,84)
                    with tr(0,0,0,.168):motif(int(i//2),v)
    disc(0,0,168,K)
    txt('WE',0,0,92,W,'a',242)

def fold(v):
    # Two strokes enclose a whole world. Withdrawing the camera leaves (me).
    u=sm(20.95,25.68,v)
    draw=sm(20.78,23.4,v)
    resolve=sm(24.92,27.02,v)
    pinch=sm(28.83,30.03,v)
    close=sm(30.03,31.22,v)
    with tr(0,0,0,1,1-.998*pinch):
        width=mix(1216,492,u)-146*resolve
        height=mix(879,352,u)-95*resolve
        if resolve<1:
            with tr(0,0,0,(2.3-1.51*u)*sm(.71,0,resolve)*draw):
                tokens(v,u)
        if resolve:
            txt('me',0,0,183*sm(.41,1,resolve),K,'b')
        a=np.linspace(-1.08,1.08,128)
        for sign in (-1,1):
            x=sign*(width-.48*height*(1-np.cos(a)))
            y=height*np.sin(a)
            stroke(x,y,K,14+16*u,draw)
        if v<27.69:
            for y in (-427,427):
                k=sm(22.28,23.8,v)*sm(27.69,26.21,v)
                for n in range(-17,18):
                    line(n*46,y,n*46,y+copysign(20 if n%4==0 else 9,y),K,2,k)
    if pinch:
        x=944*(1-close)
        line(-x,0,x,0,K,4,pinch)
        disc(0,0,12+13*close,K,0,pinch)

def collapse(t,lettering=True):
    v=t-351
    bg(K)
    amount=sm(0,1.26,v)
    if v<1.26:line(-960,0,960,0,R,4)
    with tr():
        if v<1.26:clip(-970,-550*amount,1940,1100*amount)
        bg(rgb(R,W,sm(21.87,24.28,v)))
        if not lettering:
            with tr(0,0,0,.85):orbit_world(v,1,.88)
            return
        if v<24.6:refrain(v)
        if 20.78<v<31.88:fold(v)
        if v>30.1:
            from ending import study
            study(t)
