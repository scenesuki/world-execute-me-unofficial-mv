"""From individual memory to a broken array of worlds."""
from drawing import *
from camera import *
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
        with tr(0,0,-9*g,1-.10*z+.13*g):
            for j in range(9):
                ix=[4,6,0,2,8,3,7,1,5][j]
                x=(j%3-1)*(2182-1511*z);y=(j//3-1)*(1412-1032*z)
                h=sm(3.34+.46*ix,6.23+.46*ix,q)
                if h>=1:continue
                with plane(x*(1+h),y+h*h*1467,(1-z)*500-464*h,.6*sin(q*.93+j)*g+(j%3-1)*.93*(1-z),-.57*h,h*(j-4)*9):
                    box(-326,-177,652,354,W)
                    box(-326,-177,652,354,K,2.3,z)
                    box(-326,-177,652,41,R if j==4 else K,0,z)
                    txt('[ %02d ]'%ix,-259,-156,19,W,'m',o=z)
                    for m in range(3):disc(290-29*m,-156,7,W,0,z)
                    if j==4:
                        disc(0,-38*z,9+9*z,K)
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
                for j in range(17):
                    d=((j+v*1.58)%17)/17
                    sc=7.32**(d*2.72-1.68)
                    if sc<.095:continue
                    with tr(0,0,(d-.5)*(79+69*sin(v*.46)),sc):
                        box(-455,-265,910,530,K,8)
                        box(-455,-266,910,61,K)
                        tag('IllegalArgumentException',-415,-232,26,W,-1)
                        for i in range(3):disc(399-i*36,-230,10,W)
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
                            splitworld(0)
        if v<8.36:box(-980*h,-556*h,1960*h,1112*h,K,6)


def globe(q,stock,inkcol):
    disc(0,0,345,stock)
    for k in range(-5,6):
        a=pi*k/11
        oval(0,0,abs(339*sin(a+.23*q)),337,inkcol,3)
        oval(0,sin(a)*338,337*cos(a),33*cos(a),inkcol,3)
    disc(0,0,309,inkcol,3)
    disc(0,0,174,inkcol)
    txt('me',0,-6,104,stock,'b')
    disc(*pol(260,q*.25),46,R)
def splitworld(q):
    # Sixteen moving clipped facets, all derived from a single persistent globe.
    split=sm(0,1.6,q);copies=sm(2,3.75,q);turn=sm(4,5.88,q);press=sm(6,7.69,q)
    invert=sm(8,9.64,q);fract=sm(10,11.97,q);rec=sm(14,15.6,q)
    sink=sm(16,18.04,q);red=sm(18,19.73,q);clear=sm(20,21.89,q);lock=sm(22,23.89,q)
    if invert>0:
        w=sm(8,9.64,q)
        box(-966,-544,1932*w,1088,W)
    if red>0:
        for j in range(9):
            u=sm(18+.071*j,19.17+.071*j,q)
            box(-966+(1-u)*(j%2)*1932,-545+j*121,1932*u,123,R)
    with tr(0,-37,0,1-.12*press):
        if rec>0:
            for j in range(7):
                z=(j+q*.93)%7/7
                with tr(0,0,(z-.5)*43,.29+2.7*z*z):
                    box(-398,-310,796,620,K,6,rec*sin(pi*z)*(1-sink))
                    for y in [-270,270]:txt('EXECUTION',0,y,58,K,'d',713,o=rec*(1-sink)*sin(pi*z))
        if q<18.04:
            visible=[1] if copies==0 else [-1,1]
            # Split on a vertical diameter, then separate each hemisphere into four strips.
            for z in visible:
                for side in [-1,1]:
                    sign=side*z
                    baseX=side*(162*split+145*copies-101*press)
                    baseY=z*copies*214+side*(1-copies)*51*split
                    factor=(1-.37*copies)*(1-.88*sink)
                    for j in (range(4) if fract>0 else [0]):
                        seed=(j+4*(side>0)+8*(z>0))*91
                        lost=sm(12+sin(seed)*.5,13.7,q) if seed%3==0 else 0
                        if lost>=1:continue
                        col=K if baseX<(-966+1932*invert) else W
                        edge=W if col==K else K
                        x=(baseX+fract*286*sin(seed+1))*(1-sink)
                        y=(baseY+fract*217*cos(seed+3))*(1-sink)
                        roll=sign*turn*(q*18-46)+sin(seed)*fract*156+sink*469
                        # all strips enter the fracture in their original orientation
                        with tr(x,y,roll,factor*(1-lost),factor*(1-.45*press)*(1-lost)):
                            with tr(0,0,-19):
                                clip(0 if side>0 else -420,-420+j*210,420,842 if fract==0 else 211)
                                with tr(0,0,19):
                                    globe(q,col,edge)
                        if copies and fract<.8:
                            disc(x,y,7*copies,R)
        if split and q<3.3:
            with tr(0,0,-19):
                line(0,-578,0,-578+1140*split,R,9,sm(3.3,1.6,q))
        if q>=16.16:
            radius=sm(16.16,17.86,q)*(184+S.hit*21)*(1-clear)
            disc(0,0,radius,K)
            for j in range(8):disc(0,0,radius*(1.09+.12*j),K,3)
            if lock:
                for z in [-1,1]:
                    x=z*(990-590*lock)
                    poly([(x-100*z,-198),(x,-198),(x,198),(x-100*z,198)],K,28)
    if clear>0:
        box(-967,-545,1934,1090*clear,K)
        if lock:
            for z in [-1,1]:
                x=z*(990-590*lock)
                poly([(x-91*z,-212),(x,-212),(x,150),(x-91*z,150)],R,31)
            txt('me',0,-40,200*lock,W,'b')
def execute(t):
    q=t-319.25
    bg(K)
    if q<25.12:
        splitworld(q)
        if q<24.81:
            n=min(11,int(q/2))
            x=sm(0,.62,q)*sm(24.81,23.8,q)
            with tr(0,397+235*(1-x),0,1,x):
                box(-747,-99,1494,198,K)
                line(-747,-99,747,-99,W,3)
                txt(str(n+1).zfill(2),-603,0,118,R,'b')
                txt('EXECUTION',0,0,130+24*exp(-6*(q%2)),W,'d',844)
                for j in range(12):
                    box(513+51*(j%4),-59+44*(j//4),36,34,R if j<=n else W)
    if q>23.25:
        a=sm(23.25,25.11,q)
        with tr():
            clipdisc(0,0,1168*a)
            bg(R)
            if q<30.95:
                # Count through six stacked apertures, with one-beat depth offset.
                for i in range(6):
                    v=q-24-i
                    if v<-.28 or v>=1.125:continue
                    r=.49+.51*out(-.28,.37,v)+.61*expin(.56,1.125,v)
                    op=envelope(v,-.28,1.125,.38)
                    with tr(0,0,-6*(v-.31),r):
                        disc(0,0,335,K,0,op)
                        ticks(0,0,370,72,W,v*.2,13,4,op)
                        for j in range(i+1):arc(0,0,352,60*j-90,53,W,9,op)
                        txt(str(i+1),0,0,486,W,['b','a','s','d','b','a'][i],o=op)
                        for z in [-1,1]:
                            with tr(669*z,0,90*z):
                                txt(['EIN','DOS','TROIS','NE','FEM','LIU'][i],0,0,146,K,'d',575,o=op)
            if q>29.31:
                a=sm(29.31,30.78,q)
                with tr(0,0,0,1,a):
                    box(-980,-315,1960,630,K)
                    txt('EXECUTION',0,0,346,R,'d',1743)
        if t>=349.67:
            r=sm(349.67,351,t)
            with tr():
                clip(-1116,-650,2229*r,1300)
                storm(t)
            box(2229*r-1116,-540,23,1080,W)


def splinters(t,amount):
    # Persistent particles with camera-space Z, drift and individual tumbling.
    g=rng(73)
    n=306
    d,a,l,speed,seed=g.random((5,n))
    h=(d+t*(.043+.041*speed))%1
    phase=a*tau+t*.29+2*h
    r=184+l*467
    x=r*np.cos(phase)
    y=r*.72*np.sin(phase)
    p,z=proj(x,y,1880-3220*h,.17*sin(t*.65),.15*cos(t*.54))
    size=(5+21*seed**3)*1850/(2000+z)
    for i in range(n):
        xx,yy=p[i]
        if abs(xx)>1070 or abs(yy)>660:continue
        theta=phase[i]+t*(.49+seed[i])
        u,v=pol(size[i],theta);a1,b1=pol(size[i]*1.84,theta+.71)
        poly([(xx-u,yy-v),(xx+u,yy+v),(xx+a1,yy+b1)],W if i%4 else K,0,amount*sin(pi*h[i])**.5)
def collapse(t,lettering=True):
    bg(R)
    v=t-351
    fracture=sm(1.34,13.81,v)
    implosion=sm(21.85,30.44,v)
    # a flower returned in pieces, separated petal by petal
    a=np.linspace(0,tau,205)
    x0=interp(v,(-2,0),(2,350),(6,-170),(10,-325),(14,106),(19,330),(23,-125),(29,0))
    sc=1-.91*implosion+.22*sin(.76*v)*(1-implosion)
    with tr(x0,0,8*sin(v*.43)+implosion*85,sc):
        for j in range(24):
            h=v*.89+j*.224
            r=395+8*j+(79+S.hit*17)*np.sin(7*a+h)+42*np.sin(3*a-v*.74)
            phi=a-v*.11+j*.0047
            z=134*np.sin(a*5+h)+fracture*312*np.sin(a*3-v*.7+h)
            pts,depth=proj(r*np.cos(phi),r*np.sin(phi),z,.91*sin(.48*v),.43*cos(v*.52),1370)
            c=W if j%9<3 else K
            if v<1.34:poly(pts.tolist(),c,2.9,1,True)
            else:
                for l in range(6):
                    aa=34*l
                    chunk=pts[aa:aa+35]
                    away=fracture*(1+sin(4*l+j*.17+v*.39))**3
                    shift=36*away*np.array([cos(l+v),sin(l+v)])
                    poly((chunk+shift).tolist(),c,3.1)
        for j in range(3):
            u=(v*.12+j/3)%1
            rad=244+604*u*u
            ticks(0,0,rad,74,K,v*.28,18+42*u,2.5+3*u,sin(pi*u))
        disc(0,0,206,K)
        mask=155+38*sin(v*.53)
        disc(0,0,mask,R)
        for i in range(11):
            arc(0,0,mask-i*7,v*(24+i*6)+36*i,176,K,2.6)
        if lettering and v<16:
            for x in [0,8]:
                caption('IF' if x==0 else 'THEN',0,-46,72,v,x-.9,x+3.8,W,'a',160 if x==0 else 258)
                caption('I CAN',0,58,78,v,x-.21,x+3.9,W,'d',254)
    splinters(v,sm(-1,7,v)*sm(31.7,28,v))
    if not lettering:return
    for j in range(2):
        w=v-3.32-j*7.95
        if 0<w<5.49:
            e=sm(0,1.5,w);f=sm(3.73,5.47,w)
            with plane((1-2*j)*3010*(1-e-f),0,1597*(1-e)-915*f,(1-2*j)*(.61-.27*e),-.125,(-10+21*j)+9.7*sin(.7*v)):
                for k in range(9):
                    y=(k-4)*(33+17*f)
                    xx=(72+160*f)*sin(k*4+v*1.46)*(.06+j*.24+1-e+f)
                    with tr(xx,y):
                        clip(-1570,-16.8,3140,34)
                        box(-1370,-19,2740,39,K)
                        txt('EXECUTION',0,-y,257,W if k%4 else R,'d',1526)
    if 15.76<v<24:
        a=envelope(v,15.77,23.95,1.24)
        with tr(-376,0,-12,a):
            for i in range(17):
                d=sm(17+i*.093,21.76,v)
                with tr(d*176*sin(i*1.69),-179+i*21):
                    clip(-655,0,1310,22)
                    txt('you',0,178-i*21,330,K,'b',734,o=1-d)
        caption('?',416,-40,490,v,17.45,20.84,K,'b')
        caption('execute( )',0,345,119,v,19.3,23.54,W,'m')
    if v>22.31:
        k=sm(22.31,26.91,v)
        for j in range(15):
            ang=(1-implosion)*(41+8*j)-v*2
            with tr(0,0,ang):
                oval(0,0,(282+60*j)*(1-.76*implosion),191+36*sin(j+v),K,3,k)
                arc(0,0,284+27*j,24*j+t*5,71,W,3,k)
        disc(0,0,186*k,K)
        caption('WE',0,0,110,v,23.89,29.43,W,'a',255)
        for n in range(2):
            x=(-1)**n*(122+431*(1-k))
            disc(x,-76+126*k,13,R if n else W,0,k*sm(29.5,27.85,v))
def storm(t):
    if t<380.38:return collapse(t)
    from ending import finale
    link(t,380.38,383,collapse,finale,'lens',edge=K)
