"""Twelve impacts. One graticule, progressively deprived of its coordinates."""
from camera import *
from score import execution_phase

def globe(q,paper,inkcol):
    disc(0,0,345,paper)
    for k in range(-5,6):
        a=pi*k/11
        oval(0,0,abs(339*sin(a+.23*q)),337,inkcol,3)
        oval(0,sin(a)*338,337*cos(a),33*cos(a),inkcol,3)
    disc(0,0,309,inkcol,3)
    disc(0,0,174,inkcol)
    txt('me',0,-6,104,paper,'b')
    disc(*pol(260,q*.25),46,R)

def facets(q,paper,inkcol):
    split=out(0,1.67,q)
    copies=sm(2,3.64,q)
    turn=sm(4,5.52,q)
    press=sm(6,7.56,q)
    shock=sm(10,11.92,q)
    sink=sm(16,17.95,q)
    # A clipped hemisphere is copied across the fold, then divided into plates.
    for z in ([1,-1] if copies else [1]):
        for side in (-1,1):
            for j in (range(4) if shock else [0]):
                key=j+4*(side>0)+8*(z>0)
                i=key*2.39996
                gone=sm(12+.25*(key%4),13.5+.12*(key%3),q) if key%3==1 else 0
                if gone>=1:continue
                x=side*(103*split+85*copies+140*press)
                y=z*copies*247+side*(1-copies)*split*85
                x+=shock*368*sin(i)
                y+=shock*245*cos(i*3)
                a=side*z*turn*(93+8*(min(10,q)-5))+shock*172*cos(i)+sink*320
                sc=(1-.22*copies)*(1-.95*sink)*(1-gone)*(1+shock*(.42+.33*sin(q*2+i)))
                with tr(x*(1-sink),y*(1-sink),a,sc,sc*(1-.56*press)):
                    with tr(0,0,-19):
                        clip(0 if side>0 else -420,-420+j*210,420,211 if shock else 841)
                        with tr(0,0,19):globe(q,paper,inkcol)

def strike_type(q,col,stock):
    if not 0<q<18.1:return
    n=int(q/2)
    beat=q%2
    weight=out(0,.31,beat)*sm(1.94,1.36,beat)
    if not weight:return
    # The word itself is split, duplicated, rolled, flattened and erased.
    angle=[-19,0,85,0,12,-9,7,0,-16,0][n]
    scale=1+.12*exp(-beat*6)
    with tr(0,0,angle,scale):
        if n==7:
            for i in range(8):
                u=(i+q*1.24)%8/8
                with tr(0,0,17*u,3.8**(2.8*u-1.74)):
                    box(-673,-360,1346,720,K,5,weight*sin(pi*u))
                    for y in (-282,282):txt('EXECUTION',0,y,128,K,'d',1292,o=weight*sin(pi*u))
            return
        if n==8:
            with tr(0,0,0,1-.91*sm(.12,1.98,beat)):
                for j in range(5):
                    txt('EXECUTION',0,(j-2)*206,190,R if j==2 else K,'d',1643,o=weight)
            return
        if n==2:
            for s in (-1,1):
                txt('EXECUTION',0,642*s,204,R,'d',927,o=weight)
            return
        if n==1:
            for s in (-1,1):
                with tr(0,278*s):
                    txt('EXECUTION',0,0,245,stock,'d',1660,14,weight)
                    txt('EXECUTION',0,0,245,R,'d',1660,o=weight)
            return
        if n==3:
            for s in (-1,1):
                for j in range(6):
                    txt('EXECUTION',0,s*(191+j*59),49-j*3,col,'d',1663,2,weight*(1-j*.14))
        if n==0:
            with tr(0,0,90):
                # Press the lettering against the cutting edge.
                for s,word_ in [(-1,'EXECU'),(1,'TION')]:
                    txt(word_,s*249,0,159,stock,'d',436,14,weight)
                    txt(word_,s*249,0,159,R,'d',436,o=weight)
            return
        for j,c in enumerate('EXECUTION'):
            dx=(j-4)*186
            lost=sm(.22,.8,beat) if n==6 and j%2 else 0
            v=sm(.52,1.78,beat) if n in (5,6) else 0
            with tr(dx,128*v*sin(3.5*j+q),v*sin(j*2)*36):
                for k,w in [(stock,18),(R,0)]:
                    txt(c,0,0,287 if n!=3 else 166,k,'d',156 if c!='I' else 95,w,weight*(1-lost))

def plates(q,paper,inkcol):
    cut=sm(0,.65,q)
    turn=sm(4,5.53,q)
    sink=sm(16,18,q)
    strength=sm(0,.56,q)*sm(18,16,q)
    with tr(0,-37*(1-cut),turn*90+23*sink):
        for s in (-1,1):
            line(-1660,s*364,1660,s*364,inkcol,1.7,strength*.56)
            for j in range(-9,10):cross(j*109,s*364,6,inkcol,2,strength)
        ticks(0,0,421,144,inkcol,q*.13,20,2.5,strength*.78)
        pulse=exp(-6*(q%2))*cut
        with tr(0,0,0,1+.24*cut+.085*pulse):
            facets(q,paper,inkcol)
    if q<4:
        with tr(0,0,-19):
            line(0,-668,0,-668+1336*out(0,.6,q),R,10,sm(4,2,q))
    strike_type(q,paper,inkcol)

def brackets(q):
    strength=sm(20,21.85,q)
    lock=out(22,23.12,q)
    if strength:
        half=1080*(1-strength)+2
        box(-970,-550,1940,550-half*.5,K)
        box(-970,half*.5,1940,550-half*.5,K)
        line(-960,0,960,0,W,2,sm(20,21.2,q)*sm(22.15,21.69,q))
    if q>=21.8:
        bg(K)
        with tr(0,0,0,1-.18*lock):
            txt('me',0,0,228,W,'b',o=sm(21.81,22.41,q))
            for z in [-1,1]:
                x=z*(1240-805*lock)
                poly([(x-104*z,-275),(x,-275),(x,275),(x-104*z,275)],R,35)

def splitworld(q):
    bg(K)
    if q<18:
        inv=sm(8,9.15,q)
        edge=mix(-1670,1670,inv)
        if inv<1:plates(q,W,K)
        if inv:
            with tr():
                mask=sk.Path.Polygon([(-2560,-550),(edge+190,-550),(edge-190,550),(-2560,550)],True)
                C.clipPath(mask,doAntiAlias=True)
                bg(W)
                plates(q,K,W)
    if 16<q<21.82:
        k=sm(16,18,q)
        box(-970,-550,1940,1100,W,0,k**5)
        r=304*k
        disc(0,0,r,K)
        for j in range(17):
            oval(0,0,r*(1.12+j*.139),r*(1.03+.04*j),K,2.4,k)
        if q>=18:
            # Ink grows out of the puncture. The overwritten word survives
            # only inside the advancing red region.
            fill=out(18,20.9,q)
            with tr():
                clipdisc(0,0,1210*fill)
                bg(R)
                for j in range(-2,3):
                    txt('EXECUTION',0,j*262,251,K,'d',1820,0 if j==0 else 4)
    if q>20:brackets(q)

def numbers(q):
    amount=sm(23.4,24.25,q)
    with tr():
        clip(-970,-545*amount,1940,1090*amount)
        bg(R)
        for j in range(11):
            d=((q-23)*1.4+j)%11/11
            size=1250*d**2
            with tr(0,0,17*(d-.5)):
                box(-size,-size*.59,2*size,1.18*size,K,2+7*d,sin(pi*d))
        for i in range(6):
            v=q-24-i
            if not -.26<v<1.19:continue
            scale=.26+.74*out(-.26,.26,v)+2.1*expin(.55,1.19,v)
            op=envelope(v,-.26,1.19,.29)
            with tr(0,0,-5+v*12,scale):
                txt(str(i+1),0,0,764,K,['b','a','s','d','b','a'][i],o=op)
                for z in (-1,1):
                    with tr(562*z,0,90*z):
                        txt(('EIN','DOS','TROIS','NE','FEM','LIU')[i],0,0,110,W,'d',506,o=op)
        if q>29.27:
            k=sm(29.27,30.53,q)
            box(-980,-555*k,1960,1110*k,K)
            txt('EXECUTION',0,0,362*k,R,'d',1743,o=k*sm(31.5,30.98,q))
            cut=sm(30.9,31.6,q)
            line(-960,0,960,0,R,4,cut)

def execute(t):
    q=execution_phase(t)
    if q<24.25:splitworld(q)
    if q>23.4:numbers(q)
