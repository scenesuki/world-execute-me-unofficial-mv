"""A rotating fruit is cut into contours which dissolve into sound."""
from movement import *

def aubergine(v):
    # The long axis bows away from the stem. Round the poles independently
    # so the shoulder stays narrow for the first third of the fruit.
    t=.5-.5*np.cos(v)
    x=144-346*t+98*np.sin(pi*t)
    y=-328+668*t
    normal=np.arctan2(346-98*pi*np.cos(pi*t),668)
    bulb=np.clip((t-.225)/.585,0,1)
    r=89+86*bulb**2*(3-2*bulb)
    pole=np.maximum(np.maximum(1-t/.157,(t-.735)/.265),0)
    return x,y,normal,r*np.sqrt(np.maximum(0,1-pole**2))

def calyx(detail):
    # A fluted cut stem and splayed sepals sit on the same moving pole.
    stem=bez((-26,9),(-18,-36,7,-97,61,-114),(86,-90),
             (42,-65,32,-23,31,14))
    path(stem,K)
    for j in range(1,7):
        v=j/7
        path(sk.Path().moveTo(-24+54*v,6).cubicTo(-19+54*v,-41,13+20*v,-84,
                                                    61+23*v,-111+22*v),W,1.5)
    for x0,y0,x1,y1 in [(-19,3,-123,94),(9,4,117,97),
                         (-13,6,-78,147),(14,3,73,128),(1,0,-13,164)]:
        def leaf(k):
            return (x0+52*k,y0+12, x1*.78+29*k,y1*.43, x1,y1)
        e,f,g,h,_,_=leaf(1)
        p=sk.Path().moveTo(x0,y0).cubicTo(*leaf(-1)).cubicTo(g,h,e,f,x0,y0).close()
        path(p,K)
        path(p,W,2.6 if detail else 4)
        if detail:
            for k in (-.58,0,.58):
                path(sk.Path().moveTo(x0,y0).cubicTo(*leaf(k)),W,1.2,.85)
    disc(0,3,22,K)
    oval(73,-101,11,7,W,2)

def fruit(q,detail=1):
    u=sm(5.87,8.62,q)
    peel=sm(3.56,6.14,q)*(1-u)
    a=np.linspace(0,tau,111 if detail else 57)
    v=np.linspace(0,pi,97 if detail else 48)[:,None]
    h=np.cos(v);f=np.sin(v)
    sx,sy,normal,r=aubergine(v)
    phi=a[None,:]+q*.32+v*.36
    r=mix(r,366*f,u)*(1+.068*u*np.sin(phi*6)+mix(.018,.027,u)*np.cos(phi*3+q*.5))
    x=(1-u)*sx+r*np.cos(phi)*np.cos(normal*(1-u))
    y=mix(sy,-327*h,u)+r*np.cos(phi)*np.sin(normal*(1-u))-23*u*np.cos(6*phi)*f
    z=r*np.sin(phi)
    angle=-.24-.13*sin(q*.94)-1.27*sm(7.65,10.8,q)
    pts,dep=proj(x.ravel(),y.ravel(),z.ravel(),.19*sin(q*.85)*(1-u),angle,1530)
    pts=pts.reshape(len(v),-1,2)
    dep=dep.reshape(len(v),-1)
    col=rgb(K,R,u)
    row=np.arange(len(v))
    shift=(1+np.sin(row*.31))**2*47
    pts[:,:,0]+=peel*shift[:,None]
    pts[:,:,1]+=peel*(row[:,None]-len(v)/2)*2.4
    # Edge-on rings have zero projected area. A continuous skin behind
    # them keeps the bend solid until the latitudes separate.
    if peel<1 and u<1:
        skin=(1-peel)*(1-u)
        left=pts[row,pts[:,:,0].argmin(1)]
        right=pts[row,pts[:,:,0].argmax(1)]
        poly(np.concatenate((left,right[::-1])).tolist(),col,0,skin)
    for j in np.argsort(-dep.mean(1)):
        p=pts[j]
        poly(p.tolist(),col)
        poly(p.tolist(),W,1.72 if detail else 2.8,.93,True)
        if detail and j%3==1:
            k=int(np.argmin(dep[j]))
            disc(*p[k],2.9,W)
    if detail:
        sel=dep<np.mean(dep,axis=1)[:,None]
        for j in range(0,len(a),4):
            valid=np.flatnonzero(sel[:,j])
            if len(valid)<3:continue
            poly(pts[valid,j].tolist(),W,1.1,.61)
    if u<1:
        # Tapered highlights follow the curvature of the growing bulb.
        if detail and peel<1:
            for edge,length,border in [(.18,.87,6),(.24,.76,2.4)]:
                m=(v[:,0]>.31*pi)&(v[:,0]<length*pi)
                p=mix(left[m],right[m],edge)
                w=border*np.sin(np.linspace(0,pi,len(p)))[:,None]**.78
                p=np.concatenate((p+w*[1,.56],(p-w*[1,.56])[::-1]))
                poly(p.tolist(),W,0,skin*.94)
        with tr(*pts[0,0],5,1-u):calyx(detail)

def section(q,op=1):
    # Six lobes of a polar rose contain rows of points arriving at the focus.
    a=np.linspace(0,tau,320)
    k=sm(2.1,6.8,q)
    with tr(0,0,18*q+60*k,op):
        disc(0,0,344,R)
        for j in range(6):
            with tr(0,0,60*j):
                rho=np.linspace(.07,1,21)[:,None]
                v=np.linspace(-pi,pi,97)[None,:]
                x=96*rho*np.sin(v)*(1+.4*np.cos(v))
                y=-188-rho*(125*np.cos(v)+14*np.cos(2*v))
                poly(coord(x[-1],y[-1]),W)
                strands(x,y,R,2.2)
                for s in (-1,1):
                    for l in range(7):
                        e=sm(.12*l,.12*l+.31,k)
                        with tr(s*(19+8*l)*(1-e),(-94-26*l)*(1-e),-18*s,1-e):
                            oval(0,0,7.5,15,K)
                disc(0,-318,4.5,W)
        for i in range(4):
            b=352+i*8+9*np.sin(6*a)
            stroke(b*np.sin(a),b*np.cos(a),K,2)
        star(0,0,87-54*k,W,6,.44,0)
        disc(0,0,19+12*k,K)

def harvest(t):
    q=t-159
    bg()
    p=sm(3.83,9.24,q)
    center=mix(-336,293,p)
    x=mix(548,-572,p)
    shift=sm(12.63,15.8,q)
    with tr(-2.8*center*shift,0,0,1+1.8*shift):
        tilt=mix(17+3*sin(q*.89),-13,p)*(1-p)
        scale=mix(.96+.05*sin(q*.66),.9+.08*sin(q*.66),p)
        with tr(center,0,tilt,scale):
            if q<11.02:fruit(q)
            if q>9.02:section(q-8,sm(9.02,11,q))
        for i in (0,8):
            v=q-i
            if not -1<v<8.28:continue
            u=envelope(v,-.98,8.24,1.36)
            if q>12.41:u*=sm(14.32,12.41,q)
            target=(x,47+98*sin(q*.81))
            braid(q*.68,(center+112*(1-p),-76),target,23,188,u)
            with tr(center,0):
                seedfield(q,sm(2.58,6.21,v),(target[0]-center,target[1]),K if not i else R)
            glint(*target,(24+12*sm(2,6,v))*u)
            for j in range(5):
                arc(*target,54+21*j,53*q+32*j,109,W if j==1 else K,1.9,u)
            with tr(*target):
                glyphring('NUTRIENTS' if not i else 'ANTIOXIDANTS',161,8*v-21,8.2,25,K,u*envelope(v,1.9,6.45,.93))
    if shift:
        # A vibrating string cuts across the fruit. The cut continues as a whisker.
        y=850-1700*sm(13.73,15.89,q)
        with tr(0,0,-14):
            with tr():
                clip(-1250,y,2500,1750)
                with tr(0,0,14):cat(t)
            if y>-610:line(-1230,y,1230,y,K,11*shift)

@lru_cache(1)
def feline_rings():
    # Nested contours of a single spline describe
    # the silhouette of a resting cat seen from behind, with no face or eyes.
    path_=bez((-158,-327),(-173,-441),(-104,-392),(-38,-400),(20,-396),
              (100,-461),(90,-347),(137,-259,92,-184,53,-149),
              (147,-12,68,3,207,113),(290,191,266,284,223,331),
              (152,412,-151,394,-229,354),(-273,328,-258,230,-223,166),
              (-152,64,-190,-76,-118,-158),(-222,-249,-155,-293,-158,-327))
    pm=sk.PathMeasure(path_,True)
    p=np.array([tuple(pm.getPosTan(float(s))[0]) for s in np.linspace(0,pm.getLength(),377)])
    return p

def resonance(q,mini=False):
    curves=feline_rings()
    phase=np.linspace(0,tau,len(curves))
    active=sm(2.4,4,q)
    amp=active*(.33+.67*S.held)
    # The bands revolve over a saddle, rather than scaling an illustration.
    idx=np.linspace(0,1,47 if not mini else 25)[:,None]
    center=67*np.cos(phase*2+q*.41)*idx*(1-idx)
    xx=curves[:,0]*idx+center+49*np.sin(idx*7+q*.73)*(1-idx)
    yy=curves[:,1]*idx+21*np.sin(phase*9+idx*16+q*1.17)*idx*(1-idx)
    depth=145*np.sin(idx*pi/2+phase*.7)*idx*(1-idx)
    xx+=depth*np.sin(q*.51)
    yy+=amp*13*np.sin(22*phase+q*14+idx*21)*np.sin(idx*pi)
    poly(curves.tolist(),K)
    strands(xx,yy,W,2.15)
    # The tail is an open spiral which releases its wave into the field.
    v=np.linspace(0,1,198)[None,:]
    h=np.linspace(-1,1,17)[:,None]
    a=v*6.15+.49
    r=(375-319*v)+h*(23-9*v)
    x=186+r*np.sin(a)-366*(1-v)**4
    y=92+.79*r*np.cos(a)+52*np.sin(pi*v)*sin(q*.69)
    strands(x,y,K,2.6)
    if not mini:
        for sign in [-1,1]:
            for j in range(7):
                v=np.linspace(0,1,141)
                p=sign*(107+1110*v)
                wave=(4+49*amp)*np.sin(v*29-16*q+j*.23)*np.sin(pi*v)
                z=-222+9*j+(j-3)*127*v+wave+124*np.sin(5*v)*v
                stroke(p,z,R if sign==1 and j==3 else K,3 if j==3 else 1.65)
        for j in range(4):
            v=(q*.55+j/4)%1
            arc(0,-123,92+768*v,20,141,R,2.6,(1-v)*amp)

def cat(t):
    q=t-175
    bg()
    with cam(q,(-2,0,576,-12,3.04),(.15,-78,147,0,1.29),(2.6,-231,28,-5,1.04),
             (4.8,-256,25,-2,.94),(6.41,-497,59,0,1.21),(8,-1750,542,4,2.28)):
        resonance(q)
        u=envelope(q,2.51,7.62,.93)
        xx=551+144*sin(q*.41)
        glint(xx,-165+12*sin(q*9),29*u)
        for i in range(3):
            arc(xx,-165,(53+i*26+S.note*19)*u,70*q+31*i,228,R,2,u)
    if q>6.12:
        with tr():
            # Each oscillation opens a slit onto a distant celestial plane.
            slots=sk.Path()
            for j in range(23):
                y=j*48-548
                h=sm(6.13+j*.034,7.17+j*.034,q)
                slots.addRect(sk.Rect.MakeXYWH(963-1927*h,y,1930*h,49))
            C.clipPath(slots)
            universe(t)

def cosmos(q,loss=0):
    # The outer torus stops until its small red focus returns.
    clock=min(q,2.08)+max(0,q-4.37)*(1-loss)
    a=np.linspace(0,tau,241)
    lens=Lens((552*sin(clock*.54),-289*cos(.69*clock),-1460),roll=.13*clock)
    paths=[]
    for j in range(33):
        b=tau*j/33
        d=250+152*cos(b+clock*.33)
        r=514+d*np.cos(3*a+.16*clock)
        phase=a*2+clock*.19+b*.12
        xyz=np.stack([r*np.cos(phase),r*np.sin(phase),d*np.sin(3*a+.16*clock)+146*sin(b)],1)
        if loss:
            xyz+=loss*np.array([372*sin(j*17),480*cos(j*13),353*sin(3*j)])
        paths.append((xyz,W if j%10 else R,2.2 if j%10 else 4,.79))
    lens.paint(paths)
    for j in range(6):
        with tr(0,0,j*30+clock*5):
            rx,ry=1030+59*j,246+83*j
            oval(0,0,rx,ry,W,1.5,.64)
            theta=clock*.77+j
            x=rx*cos(theta);y=ry*sin(theta)
            disc(x,y,21+6*j,W)
            disc(x+10,y-5,19+6*j,K)
    k=sm(2,4.32,q)
    x,y=786*(1-k),-324*sin(pi*k)
    if loss<1:
        disc(x,y,26+12*k,R,0,1-loss)
        disc(x,y,46+5*k,W,2,1-loss)
    if 4.3<q<6.5:
        v=sm(4.3,6.5,q)
        disc(0,0,1000*v,R,4,1-v)

def universe(t):
    q=t-183
    bg(K)
    g=rng(44)
    x,y,z=g.uniform(-1,1,(3,689))
    with cam(q,(-2,-481,31,-42,1.59),(.3,41,-12,-18,1.16),(2,0,0,0,.79),
             (4.25,0,0,0,.79),(5.63,0,0,0,.95),(6.74,0,0,0,1.48),(8,0,0,0,4.81)):
        dots(coord(x*1512,y*831),W,3.5,.85)
        dots(coord(x[::13]*1512,y[::13]*831),W,7)
        cosmos(q)
    if q>6.25:
        disc(0,0,mix(39,1280,expin(6.25,8,q)),R)

def life(t):
    if t<175:harvest(t)
    elif t<183:cat(t)
    else:universe(t)
