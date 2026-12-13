"""Switches and absences. The ring in the last chorus is a specimen mount."""
from drawing import *
from camera import *
from score import recent
def interlude(t):
    if t<191.2:atlas(t)
    elif t<222.5:switches(t)
    else:duet(t)
def legend(t,n,x,y):
    start=159+8*n;end=start+8
    u=envelope(t,start+(.69 if n==1 else -.28),end-(1.79 if n==2 else .64),1.04)
    if u<=.001:return
    col=(V,R,Y)[n]
    with tr(x+890*(1-u)*(-1 if n==1 else 1),y,(1-u)*9):
        for i in [-1,1]:line(-353,i*355,353,i*355,K,2)
        tag('FIG. 0'+str(n+1),-350,-403,22,K,-1)
        for j in range(3):disc(224+49*j,-403,13,[V,R,Y][j])
        txt(['Eggplant','Tomato','Tabby'][n],0,-209,159,K,'b',width=686)
        tag(['Solanum melongena','Solanum lycopersicum','Felis catus'][n],0,-57,26)
        if n<2:chem(t,0,93,col)
        else:
            a=np.linspace(-1,1,256)
            for j in range(5):
                h=74*np.cos(pi*a*.5)*np.sin(34*a+t*6+.18*j)*(.5+S.voice)
                stroke(a*325,84+7*j+h,K,2.1)
        word(['NUTRIENTS','ANTIOXIDANTS','PURR'][n],0,269,668,95,(t-start-3.16)*1.73,col if n<2 else K)
def slide_specimen(t,x,y,u):
    # Two neighbouring leaves in the atlas. The camera travels along the
    # binding. At the end of the glide the second page lies flat.
    for n in (0,1):
        d=n-u
        if abs(d)>=1: continue
        roll=-7*d
        with plane(x+2240*d,y+36*d,485*d*d,d*1.08,.06*sin(pi*u),roll):
            disc(0,0,442,W)
            disc(0,0,442,K,2)
            disc(0,0,430,K,1)
            for j in range(3):arc(0,0,456-j*9,60*t+j*120,66,K,1.5)
            if n==0:
                with tr(0,0,-25+5*sin(1.44*(t-159)),.87):eggplant(t-159)
            else:
                with tr(0,0,4*sin(t-168),.99):tomato(max(0,t-167))
    if 0<u<1:
        w=sin(pi*u)
        with tr(x+2240*(.5-u),0,-6):
            line(0,-685,0,685,K,2,w)
            for n in range(-8,9):
                box(-18,n*75-12,36,24,R,0,w)
                line(-12,n*75,12,n*75,W,3,w)

def atlas(t):
    bg()
    if t>=182.84:return cosmos(t)
    # Carry one rim left -> right. A growing section exposes the second fruit.
    x=interp(t,(159,-336),(161,-398),(165,-398),(168.7,387),(173,412),(176.6,-382),(180,-392),(182.84,-194))
    y=interp(t,(159,12),(166,-26),(169,48),(172,6),(176,-10),(180,14),(182.84,9))
    if t<167:legend(t,0,460,24)
    if 167<=t<175:legend(t,1,-434,23)
    if t>=175:legend(t,2,476,21)
    u=sm(165.77,168.38,t)
    if 0<u<1:return slide_specimen(t,x,y,u)
    fruit=sm(158.74,161.42,t)
    eye=sm(173.54,175.78,t)
    jump=sm(180.82,182.93,t)
    z=1+.21*sin(pi*u)+.35*sin(pi*eye)+3.16*jump
    with tr(x-142*(z-1)*jump,y+30*(z-1)*jump,0,z):
        for j in range(10):
            disc(0,0,343+j*2,K if j%2==0 else R,1.5,.08*(1-fruit))
        disc(0,0,343+99*fruit,K,2)
        disc(0,0,331+99*fruit,K,1,fruit)
        for j in range(3):
            arc(0,0,456-j*9,60*t+j*120,66,K,1.5,fruit)
        if t<168.38:
            with tr(0,0,-25+26*u+5*sin(1.44*(t-159))*fruit,.87*sm(156,161,t)):
                eggplant(t-159)
        if t>165.77:
            with tr():
                disc(0,0,428,W)
                with tr(0,0,-51*(1-u)+4*sin(t-168),.99):
                    tomato(max(0,t-167))
        if t>173.54:
            a=interp(t,(173.54,128),(174.9,128),(176.62,0))
            rr=683*eye
            with tr():
                if eye<1:clipdisc(0,0,rr)
                disc(0,0,426,W)
                zoom=1+1.53*sin(eye*pi)
                with tr(-142*a/128*zoom,29*a/128*zoom,0,zoom):
                    tabby(t-175)
            if 0<eye<1:disc(0,0,rr,K,4*sin(pi*eye))
            for i in range(7):
                w=sm(176,178,t)*sm(182,180,t)
                phi=series(150)
                r=447+10*i+S.voice*19*np.sin(phi*26+8*t)
                stroke(r*np.cos(phi),r*np.sin(phi),K,1.5,w,True)
    if t>181.11:
        # The pupil becomes a window. The next set is already live inside it.
        k=sm(181.11,182.84,t)
        px=x+142;py=y-29
        with tr():
            clipdisc(px,py,1400*k)
            cosmos(t)
        disc(px,py,1400*k,K,8)
def cosmos(t):
    q=t-183
    bg(K)
    u=sm(187.9,191.2,t)
    if u<1:
        with tr(0,0,q*3,2.23-1.23*sm(-1.2,3.4,q)+u*1.54):
            p=rng(7).uniform(-1350,1350,(455,2))
            dots(p.tolist(),W,2.8,.76*(1-u))
            for x,y in p[::15]:star(x,y,(9+12*S.hi)*(1-u),W,4,.105)
            for j in range(9):
                with tr(0,0,20*j):
                    w=618+37*cos(j+q)
                    oval(0,0,w,193,W,1.9,.81*(1-u))
                    a=q*.65+j
                    disc(w*cos(a),193*sin(a),11+j*2,W,0,1-u)
            disc(0,0,224,K)
            wheel(q,233,1-u,W)
        if q<4.45:
            with tr(0,0,0,.74*sm(-1.5,.76,q)*sm(4.45,3.4,q)):gaze(q,sm(-1.4,.21,q))
        glyphring('E X I S T E N C E',339,q*7,7,40,W,envelope(q,3.1,6.39,.78))
    r=sm(3.29,4.57,q)
    disc(0,0,158*r*(1-u)+1211*u,R)
    txt('you',0,0,97,W,'b',o=r*(1-u))
    if t>188.44:keytype(t)
def character(c):
    # Equal arc-length sampling allows the same ribbon to bend into F, M or S.
    if c=='S':
        u=np.linspace(0,1,53)[:,None]
        def cubic(a,b,c,d):
            return ((1-u)**3*np.array(a)+3*u*(1-u)**2*np.array(b)
                   +3*u**2*(1-u)*np.array(c)+u**3*np.array(d))
        upper=cubic((153,-181),(0,-338),(-347,-65),(0,0))
        return np.concatenate([upper,-upper[::-1]])
    p={'F':[(196,-220),(-183,-220),(-183,0),(94,0),(-183,0),(-183,240)],
       'M':[(-193,220),(-193,-220),(0,53),(193,-220),(193,220)],
       'A':[(-188,224),(-36,-222),(36,-222),(188,224),(117,52),(-117,52)],
       'P':[(-158,224),(-158,-220),(72,-220),(155,-166),(165,-47),(104,10),(-158,10)]}[c]
    d=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
    return np.stack([np.interp(np.linspace(0,d[-1],106),d,v) for v in np.array(p).T],1)
def keytype(t):
    e=sm(188.44,191.21,t)*sm(195.19,192.97,t)
    if e<=.03:return
    with tr(0,0,-6,(.44+.56*e),e):
        for i in range(-3,4):
            txt('SWITCH',(1-2*(i%2))*(t-191.15)*135,i*219,201,K,'d',1720,st=0 if i==0 else 3)
def switches(t):
    # A moving terminator exposes the same type in reverse ink. The paper
    # and the lettering never meet at an intermediate grey.
    night=sm(207.19,209.68,t)
    if night<1:alphabet(t,0)
    if night>0:
        if night==1:return alphabet(t,1)
        with tr():
            r=1950*night
            clipdisc(-636,305,r)
            alphabet(t,1)
        disc(-636,305,r,R,8)
def alphabet(t,palette):
    u=sm(193.05,195.42,t)
    v=sm(207.19,209.68,t)
    fade=sm(218.35,214.49,t)
    bg(K if palette else rgb(R,W,u))
    keytype(t)
    l=sm(193,194.6,t)
    if l>0 and fade>0:
        xx=interp(t,(193,-627),(194.7,-343),(196.35,-323),(197.6,293),(198,293),(200,246),(205.4,249),(207,249),(210,-273),(212.3,-273),(213.57,266),(217,0))
        a=character('F');m=character('M')
        f=sm(196.49,197.28,t)
        aa=mix(a,m,f)
        d=sm(208.05,208.87,t)
        r=sm(212.51,213.28,t)
        aa=mix(aa,mix(character('S'),m,r),d)
        twist=sin(pi*f)+sin(pi*r)
        k=W if palette else K
        # Camera tracks the ribbon as it crosses the field.
        for i in range(3):
            with tr(xx-i*12*(1+twist),-12+i*6,9*twist+i*twist*2,1-.019*i):
                poly(aa.tolist(),R,3,.71*l*fade)
        with tr(xx,-12,9*twist,1,l*fade):
            poly(aa.tolist(),k,68)
            poly(aa.tolist(),R if palette else W,3,.6)
        if 198.32<t<208.9:
            u2=envelope(t,198.32,208.9,1.62)
            day=sm(204.41,205.12,t)
            p=mix(character('A'),character('P'),day)
            with tr(-309,-10,-8*sin(day*pi),u2):
                poly(p.tolist(),k,68)
            with tr(0,0,180*day):
                wheel(t,426,u2,R)
                disc(0,-426,59*u2,R)
                if day>.01:disc(20,-449,45*day*u2,W)
        for start,end,tag1,tag2 in [(193.04,199.4,'F','M'),(207.1,215.39,'S','M')]:
            if start<t<end:
                s=1-2*sm(start+2.87,start+3.74,t)
                caption('ROLE' if tag1=='S' else 'GENDER',0,394,37,t,start,end,k,'m')
                caption(tag1+'   /   '+tag2,0,-402,43,t,start,end,k,'m')
                for j in range(6):
                    with tr(668*s,0,j*30,.69*envelope(t,start,end,.81)):
                        oval(0,0,27+5*j,224,R,2.3)
    if t>214.1:trance(t)
def trance(t):
    q=t-215
    p=sm(214.1,216.53,t)
    e=sm(218.57,222.5,t)
    a=np.linspace(0,tau,196)
    for j in range(17):
        rr=124+64*j+26*sin(q*2+j*.49)
        phase=a+q*.24+j*.086
        x=rr*np.cos(phase)
        y=rr*np.sin(phase)
        # loops unroll into two travelling sound waves
        z=1 if j%2 else -1
        ray=(j//2)*7
        xs=np.linspace(-1150,1150,len(a))
        yy=waveform(xs,t,z,ray)
        stroke(mix(x,xs,e),mix(y,yy,e),R if z>0 else W,3.1+p*(1-e)*5,p*(1-.05*ray/5))
    q1=envelope(t,215.02,221.37,1.14)
    if q1:
        with tr(0,0,5*sin(q),q1):
            box(-564,-134,1128,268,K)
            txt('TRANCE',0,0,185,W,'i',971)
def waveform(xs,t,z,j):
    u=sm(223,231.34,t)
    # Two different voices share one phase and pitch only when locked.
    w=xs*(.010+.0015*S.melody)+(t-223)*1.8+j*.008
    h=105+73*S.held+35*S.drum
    p=w+(1-u)*z*(1.52+.53*sin(t*.92))
    carrier=h*np.sin(p)*np.cos(xs*.002+t*.46)
    overtones=(1-u)*((43+25*S.note)*np.sin(p*2+z*t)+23*np.cos(p*3-z))
    return z*(1-u)*163+carrier+overtones
def duet(t):
    u=sm(229.28,234.31,t)
    light=sm(237.53,239.55,t)
    bg(K)
    if light>0:
        with tr(0,0,-18):
            box(-1340,-1140,2700*light,2280,W)
    if t<239:
        a=np.linspace(-pi,pi,257)
        xs=np.linspace(-1150,1150,len(a))
        for z in [-1,1]:
            c=R if z>0 else rgb(W,K,sm(238.07,238.55,t))
            for j in range(9 if z>0 else 8):
                r=282+8*j+26*sin(t*.89+j*.5)
                p=a+(t-231)*.55+z*pi/2
                x=mix(xs,r*np.cos(p),u)
                y=mix(waveform(xs,t,z,7*j),r*np.sin(p),u)
                f=sm(238.98,236.38,t)
                stroke(x,y,c,3.6,(1-j*.081)*f)
                if j==0:xx,yy=x[128],y[128]
            # Attacks travel down the two traces in contrary motion.
            if t<231.2:
                for age,power,note in recent(55):
                    a1=sm(222.5,223.55,t)*sm(231.2,228.88,t)
                    pos=z*1780*(age-.5)
                    yy=waveform(pos,t,z,0)
                    disc(pos,yy,(7+12*power)*a1,c,0,a1*(1-age))
                    disc(pos,yy,31*a1,c,1.6,a1*(1-age))
            w=sm(236.18,239,t)
            disc(mix(xx,z*270,w),mix(yy,0,w),33,c,0,sm(222.5,223.63,t))
        caption('VIBRATIONS',0,-437,89,t,226.46,230.87,W,'d',952)
        a=sm(230.04,235.93,t)
        if a>0:
            arc(0,0,407,-90,360*a,W,9,sm(238,236,t))
            txt('%d%%'%round(100*a),0,0,129,W,'b',maxw=469,o=envelope(t,231.19,238.32,.8))
    if t>237.23:isolation(t,light)
def isolation(t,light):
    v=t-239
    ink0=rgb(W,K,sm(238.07,238.55,t))
    fade=sm(237.23,239.58,t)
    g=fade*sm(245.67,243.46,t)
    if g:
        grid(105,ink0,.18*g,-v*7,-v*7,1350)
    for i in range(8):
        op=fade*sm(246.78-.42*i,244.35-.42*i,t)
        oval(0,0,713+i*30,268+13*i,ink0,1.8,.81*op)
    for z in [-1,1]:
        op=fade*sm(249.78 if z<0 else 242.3,248.2 if z<0 else 240.31,t)
        x=z*270 if z>0 else -270-241*sm(240.5,247.6,t)
        ticks(x,0,108,76,ink0,.24*v,19,2,op)
        disc(x,0,92,ink0,1.7,op)
    alone=sm(240.5,247.6,t)
    isolated_x=mix(-270-241*alone,0,sm(251.2,255,t))
    if v>=0:
        for n,st in enumerate([0,3.51,5.53,7.54,9.54]):
            time=v-st
            if not 0<=time<2.7:continue
            for k in range(9,-1,-1):
                u=sm(.18,2.05,time-.051*k)
                x=270-1490*u
                y=-181*sin(u*pi)
                col=R if n<=1 else K
                alpha=(1-n*.16)*(1-.091*k)*(sm(0,.41,time) if n else 1)
                disc(x,y,33-2*n,col,1.9 if k or n else 0,alpha)
        disc(isolated_x,0,33-24*alone,K)
    caption('you',270,174,77,t,238.18,241.2,R,'b')
    txt('me',isolated_x,179-120*alone,75-35*alone,ink0,'b',o=fade)
    if t>=249:
        e=sm(249,254,t)
        for i,c in enumerate('ISOLATION'):
            txt(c,(i-4)*(103+94*e),324+25*e,31,K,'m',o=envelope(t,249,254,1.1))
