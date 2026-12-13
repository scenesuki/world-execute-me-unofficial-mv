"""From individual memory to a broken array of worlds."""
from drawing import *
from camera import *
from spatial import Lens
from execution import execute,plates
def rupture(t):
    if t<287:archive(t)
    elif t<319.25:recursion(t)
    elif t<351:execute(t)
    else:storm(t)
def archive(t):
    q=t-255
    bg()
    if q<10.75:
        z=sm(0,3.14,q)
        g=sm(3.14,9.86,q)
        with tr(-298*sin(pi*z),89*sin(pi*z),-9*g-9*sin(pi*z),1-.10*z+.13*g+.27*sin(pi*z)):
            for j in range(9):
                ix=[4,6,0,2,8,3,7,1,5][j]
                x=(j%3-1)*(2182-1511*z);y=(j//3-1)*(1412-1032*z)
                h=sm(3.34+.46*ix,6.23+.46*ix,q)
                if h>=1:continue
                with plane(x*(1+h),y+h*h*1467,(1-z)*(500 if j!=4 else 0)-464*h,(.6*sin(q*.93+j)*g+(j%3-1)*.93*(1-z)),-.57*h,h*(j-4)*9):
                    box(-326,-177,652,354,W)
                    box(-326,-177,652,354,K,2.3,z)
                    box(-326,-177,652,41,R if j==4 else K,0,z)
                    txt('[ %02d ]'%ix,-259,-156,19,W,'m',o=z)
                    for m in range(3):disc(290-29*m,-156,7,W,0,z)
                    if j==4:
                        disc(0,-38*z,9+9*z,K)
                        # Adjacent frames echo the exact centre of the last
                        # isolation shot before the rest of the archive arrives.
                        txt('me',0,59+19*z,40+28*z,K,'b')
                    else:
                        clip(-322,-133,644,306)
                        with tr(0,20,0,.39):sample(ix,q)
        u=envelope(q,3.67,8.41,.89)
        if u:
            with tr(-92+52*q-214,53-9*q,-11,1,u):
                box(-863,-133,1726,266,R)
                txt('FRAGMENTS',0,0,190,W,'d',1573)
        if q>7.1:
            # Spent memory cells turn into the dots of the equation.
            u=sm(7.1,10.75,q)
            for j in range(14):
                box(-969,j*78-550,1940*sm(.025*j,.61+.028*j,u),80,K)
    else:bg(K)
    if 7.34<q<16.32:
        x,y=np.meshgrid(np.linspace(-1.26,1.26,55),np.linspace(-1.3,1.3,58))
        mask=(x*x+y*y-1)**3-x*x*y**3<=0
        x=x[mask]*354;y=-y[mask]*354+50
        speed=rng(12).random(len(x))
        assemble=np.clip((q-7.37-speed*1.55)/2.31,0,1)
        dd=np.clip((q-11.38-speed*1.45)/2.92,0,1)**2
        sig=np.sign(x-36*np.sin(y/51))
        xx=x+dd*(930+900*speed)*sig-1470*(1-assemble)**2
        yy=y+dd*236*np.sin(34*speed)+(1-assemble)*512*np.cos(8*speed)
        for j in [-1,1]:
            m=sig==j
            dots(coord(xx[m],yy[m]),R if j==1 else W,10+3*S.pulse)
        for z in [-1,1]:
            with tr(663*z,0,z*90):
                caption('maybe',0,0,118,q,8.35,12.61,W,'s')
    if q>=12:
        caption('null',0,0,139,q,12.67,16.86,W)
    if 14.92<q<25.75:
        u=envelope(q,14.97,25.75,2.28)
        for j in range(15):
            r=240+(j+q*1.35)%15*51
            with tr(0,0,180+q*2.5+j,u):
                poly([pol(r,-pi/2+i*tau/3) for i in range(3)],R if j%5==0 else W,3,.81*sin(pi*(r-240)/765),True)
        with tr(0,0,0,.82*u):gaze(q,.89-sm(21.86,25,q)*.87)
        for j in [-1,1]:caption('?',j*662,0,327,q,16.54,22.93,R,'b')
    if q>22.7:
        e=sm(22.75,25.2,q)
        with tr(0,0,-9+9*e,1,e):
            box(-1240,-748,2480,1496,W)
            for s,c in [(-1,'me'),(1,'you')]:
                caption(c,536*s,-153,178,q,22.98,28.93,K if s<0 else R,'b')
            caption('!=',0,-140,130,q,23.84,28.42,K)
            caption('world.unite(me, you)',0,171,94,q,24.26,29.76,K)
            xs=np.linspace(-99,666,179)
            h=sm(25.73,27.62,q)
            stroke(xs,269+10*np.sin(xs*.16+q),R,6,h)
        if q>27.6:
            for j in range(12):
                a=sm(27.69+.081*j,29.28+.081*j,q)
                box(-972+(j%2)*(1-a)*1944,-544+j*91,1944*a,92,K)
            with tr(0,0,0,1,sm(28,30.46,q)):
                illegal(0)
def illegal(t):
    if t<.02:
        txt('ILLEGAL',0,-171,286,R,'d',1360)
        txt('ARGUMENTS',0,158,269,W,'d',1668)
    else:
        for i in range(14):
            with tr(0,-541+i*78):
                clip(-990,0,1980,79)
                d=sm(0,3.45,t)*(sin(i*73+int(t*4)*2)*74*S.transient+sin(t*2.45+i*.63)*t*31)
                with tr(d,541-i*78):
                    txt('ILLEGAL',0,-171,286,R,'d',1360)
                    txt('ARGUMENTS',0,158,269,W,'d',1668)
def recursion(t):
    v=t-287
    bg(K)
    if v<8.36:
        illegal(v)
        for j in range(20):
            a=out(.6+j*.31,1.5+j*.31,v)
            if a<=0:continue
            xx=(j*301)%1430-738;yy=(j*199)%799-409
            with tr(xx,yy,0,a):
                box(-244,-122,488,244,W)
                box(-244,-122,488,244,K,5)
                box(-235,-114,470,45,R)
                line(195,-102,215,-82,K,3);line(215,-102,195,-82,K,3)
                tag('Exception',-211,-90,22,W,-1)
                txt('NaN',0,28,96,K,'m')
    if v>=5.98:
        h=sm(5.98,8.36,v)
        with tr():
            clip(-980*h,-556*h,1960*h,1112*h)
            if v<17.5:
                bg(R)
                # The first exception is repeated at receding depths. The
                # camera travels through each window instead of zooming a card.
                lens=Lens((281*sin(v*.68),133*cos(v*.9),-1260),roll=.36*sin(v*.65))
                for j in range(17):
                    d=((j+v*1.81)%17)/17
                    z=4950-6390*d
                    p=lens.camera([315*cos(d*5+v*.24),199*sin(6*d+v*.4),z])
                    if p[2]<lens.near:continue
                    x,y=lens.screen(p)
                    sc=lens.focus/p[2]
                    with tr(x,y,150*d-89+29*sin(v*.46),sc):
                        box(-455,-265,910,530,K,8,sm(0,.12,d))
                        box(-455,-266,910,61,K,0,sm(0,.12,d))
                        txt('IllegalArgumentException',-415,-232,26,W,'m',o=sm(0,.12,d),align=-1)
                        for i in range(3):disc(399-i*36,-230,10,W,0,sm(0,.12,d))
                with tr(0,0,0,.35+.083*S.pulse):gaze(v,1)
            if v>14.18:
                r=1270*sm(14.18,17.5,v)
                with tr():
                    clipdisc(0,0,r)
                    bg(K)
                    if v<26.4:
                        a=sm(26.4,21.84,v)
                        with tr(0,0,-v*5,1.34*a):
                            grid(132,R,.45,0,0,1200)
                            wire(v,485,W,R,1,105,97)
                        for j in range(10):
                            y=(j*178+v*380)%1200-600
                            x=sin(18*j+floor(v*2))*611
                            box(x-432,y,833*a,(3+S.transient*13)*a,R if j%4 else W)
                    if v>22:
                        a=sm(22,25,v)*sm(31,27.5,v)
                        for j in range(14):
                            d=(j+v*1.78)%14/14
                            with tr(0,0,(d-.5)*62):
                                x=1220*d**1.33
                                box(-x,-x*.56,2*x,1.12*x,R if j%2 else W,3+8*d,a)
                        with tr(0,0,0,sm(25,31.88,v)):
                            plates(0,W,K)
        if v<8.36:box(-980*h,-556*h,1960*h,1112*h,K,6)


def storm(t):
    from climax import collapse
    collapse(t)
