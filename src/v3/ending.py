"""The two lobes of a polar heart become the last two parentheses."""
from drawing import *
from camera import *
from spatial import note_trail
def finale(t):
    bg()
    if t<402:study(t)
    if t>=396.21:theorem(t)
def study(t):
    q=t-383
    eq=['πr²','cos θ','x + y','tan x','a² + b²','d / dx','(x, y)','lim x','y = f(x)','2πr','x³','sin θ']
    # Spiralling fragments are recaptured as terms, then released as questions.
    for n in range(2):
        v=q-n*8
        if not -1.9<v<6.1:continue
        k=envelope(v,-1.9,6.1,1.84)
        x=152*sin(v*.74)*k*(1-2*n)
        with tr(x,0,0,k):
            for i in range(12):
                a=30*i+v*13
                with tr(0,0,a):
                    r=375+41*sin(i*3+v*2.37)+sm(1,5.91,v)*sin(i*14)*95
                    line(0,-r+53,0,-234,K,1.9,.62)
                    txt('?' if n else eq[i],0,-r,94 if n else 58,R if i%3==1 else K,'s',maxw=174)
            disc(0,0,214,K)
            wheel(v,235,1,R)
            txt('?' if n else 'f(x)',0,-10,245 if n else 119,W,'b')
            for z in [-1,1]:
                with tr(764*z-x,0,z*90):
                    caption('QUESTION' if n else 'STUDY',0,0,118,v,-.18,4.23,K,'d',611)
        note_trail(t,0,451,1121,73,envelope(v,0,5.64,.99))
        # The repeated vowel travels through three moving type impressions.
    for n in range(2):
        v=q-8*n
        if 2.86<v<9.45:
            k=sm(2.86,4.71,v);d=sm(7.11,9.45,v)
            with tr(0,(1-k-d)*930,(-1)**n*(-9+4*sin(v*.87)),.83+.21*k):
                for j in [-2,-1,1,2]:
                    txt('love',j*132*sin(v),377*j,333,K,'b',1146,3,envelope(v,3,9.45,1.19))
                box(-1080,-197,2160,394,W)
                txt('love',0,0,325+59*S.held,R,'b',width=1184+84*sin(v*3)+54*S.melody)
                for j in [-1,1]:star(780*j,14,86+36*S.transient,K,9,.22,v*1.4)
def theorem(t):
    q=t-399
    fade=sm(396.21,401.23,t)*sm(419.74,415.43,t)
    # A ruled sheet is laid down horizontally. Both axes close through (me).
    if fade:
        line(-1080,49,1080,49,K,1.8,.58*fade)
        line(0,-605,0,605,K,1.8,.58*fade)
        for i in range(-11,12):
            line(i*83,42,i*83,56,K,1.55,fade)
            line(-7,49+i*83,7,49+i*83,K,1.55,fade)
            line(83*i,49-625*fade,83*i,49+625*fade,K,1.1,.13*fade)
            line(-944*fade,49+83*i,944*fade,49+83*i,K,1.1,.13*fade)
        txt('x',848,82,34,K,'s',o=fade)
        txt('y',33,-456,34,K,'s',o=fade)
        # Start with detached, rotating symbols. Final alignment uses real glyph advances.
        text='(x² + y² - 1)³ = x²y³'
        p,bb=letters(text,'s',0)
        f=face('s');units=f.getWidths(f.textToGlyphs(text))
        sc=72/bb.height()
        box(-476,-510,952,137,W,0,fade)
        off=0
        for i,c in enumerate(text):
            if c!=' ':
                glyph,r=letters(c,'s',0)
                d=sm(397.11+i*.067,400.18+i*.111,t)
                a=t*.53+1.41*i
                x=mix(790*cos(a),sc*(off+r.centerX()-bb.centerX()),d)
                y=mix(401*sin(a),-437+sc*(r.centerY()-bb.centerY()),d)
                with tr(x,y,(1-d)*(-1)**i*67,1+.6*(1-d)):
                    txt(c,0,0,r.height()*sc,K,'s',o=min(fade*2,1)*sm(419,416,t))
            off+=units[i]
    if q>=-.14 and t<418.81:
        z=sm(.63,7.81,q)
        a=np.linspace(-pi/2,-pi/2+tau*z,max(5,int(677*z)))
        x,y=locus(a)
        for j in range(1,5):
            amp=1+j*(.011+.004*S.hit)
            stroke(x*amp,49+y*amp,K,1.64,(.48-j*.052)*sm(418.68,415.44,t))
        stroke(x,y+49,K,7)
    if t<424.81:
        z=sm(.63,7.81,q)
        angle=-pi/2+tau*z+max(0,q-7.81)*.956
        xx,yy=locus(angle)
        a=sm(416.16,424.72,t)
        o=sm(398.86,400.08,t)*(1-a)
        disc(xx*(1-a),mix(yy+49,0,a),23,K,0,o)
        disc(xx*(1-a),mix(yy+49,0,a),37,K,2,o)
    if 7.2<q<15:
        # Track the part of the heart the red point can no longer follow.
        strength=envelope(q,7.2,15,1.47)
        a=np.linspace(0,2.6*sm(7.21,11.04,q),80)
        ax,ay=locus(a)
        stroke(ax,ay+49,R,4.4,strength)
    if q<12.2:
        d=sm(8.57,12.02,q)
        px=1211*d
        py=47-235*d-89*sin(tau*d)
        if d>.01:
            p=np.linspace(0,d,156)
            stroke(p*1211,47-235*p-89*np.sin(tau*p),R,3.4,sm(1,.68,d))
            for i in range(1,5):
                l=max(0,d-.029*i)
                disc(l*1211,47-235*l-89*sin(tau*l),22-i*3,R,2,sm(0,.32,d)*sm(1,.76,d))
        a=sm(397.31,400.1,t)
        glint(px,py,a*(28+5*S.pulse))
        txt('you',px+8,py-73,62,R,'b',o=a)
    if q>=9.41:
        for s in [-1,1]:
            with tr(649*s,42,s*90):
                caption('LOVE',0,0,102,q,10.48,19,K,'d',438)
        title(t)
def title(t):
    # Every sampled vertex of a half-heart gets its own matched position on a bracket.
    u=sm(418.8,426.72,t)
    slide=sm(425.9,435.1,t)
    squeeze=sm(446.94,448.11,t)
    size=mix(1.51,1,slide)
    cx=469*slide*slide
    radius=mix(198,112,slide)-74*squeeze
    centre=42-42*sm(419,425,t)
    if t>=418.8:
        a=np.linspace(-pi/2,pi/2,360)
        xp,yp=locus(a)
        for s in [-1,1]:
            # flat-ended parentheses change weight as the graph contracts
            h=mix(128,72,slide)
            r=radius+23*np.cos(a)
            x=s*mix(xp,r,u)+cx*u
            y=mix(49+yp,centre-h*np.sin(a),u)
            stroke(x,y,K,7+u*(15-8*slide))
    op=sm(408.41,409.75,t)*sm(447.45,446.45,t)
    if op:
        k=sm(422.65,424.15,t)
        with tr(cx,centre):
            with tr(0,0,0,1,max(.03,abs(1-2*k))):
                if k<.5:txt('me',0,0,95,K,'b',o=op)
                else:txt('me',0,0,68*size,K,'m',width=138*size,o=op)
    # A moving right-aligned prefix keeps the left parenthesis attached while extending the line.
    if t>426:
        s='world.execute'
        sz=77
        right=cx-radius-47
        for i,c in enumerate(s):
            delay=(12-i)*.67
            v=sm(426.16+delay,428.74+delay,t)
            if v<.01:continue
            hh=71 if c not in 'ldt.' else {'l':91,'d':91,'t':82,'.':18}[c]
            x=right-(12.5-i)*sz
            with tr(x,35-hh/2+(1-v)*77,-19*(1-v),v):
                txt(c,0,0,hh,K,'m',maxw=69)
        txt(';',cx+radius+87,13,83,K,'m',o=sm(436.17,437.33,t))
        if 437<t<446.44:
            u=sm(437,437.68,t)*sm(446.44,445.81,t)
            box(733,-53,10,104,R,0,u*(.5+.5*cos((t-438)*pi)))
        if t>445.2:
            box(cx-73,58,149,6,R,0,envelope(t,445.2,448.54,.72))
        # Keep a short empty-call hold through the tail of the last syllable.
        if t>448.66:box(-966,-547,1932,1094,K,0,sm(448.66,450.7,t))
