"""Perspective camera for ink paths and type. World +y points down, +z away."""
from drawing import *
from score import recent

class Lens:
    def __init__(self,eye,aim=(0,0,0),roll=0,focus=1340,near=105):
        self.eye=np.array(eye,float)
        f=np.asarray(aim)-self.eye
        f=f/np.linalg.norm(f)
        r=np.cross((0.,1.,0.),f)
        r/=np.linalg.norm(r)
        d=np.cross(f,r)
        self.view=np.stack([r*cos(roll)-d*sin(roll),d*cos(roll)+r*sin(roll),f])
        self.focus,self.near=focus,near

    def camera(self,xyz):
        return (np.asarray(xyz)-self.eye)@self.view.T

    def screen(self,p):
        return p[...,:2]*(self.focus/np.maximum(self.near,p[...,2:3]))

    def clip(self,p):
        """Cut open curves at the near plane, never bridge across the eye."""
        visible=p[:,2]>=self.near
        if visible.all():
            yield p
        elif visible.any():
            def meet(a,b):
                return a+(b-a)*((self.near-a[2])/(b[2]-a[2]))
            for segm in np.split(np.flatnonzero(visible),np.flatnonzero(np.diff(np.flatnonzero(visible))>1)+1):
                l,h=segm[0],segm[-1]
                part=p[l:h+1]
                if l:part=np.vstack((meet(p[l-1],p[l]),part))
                if h<len(p)-1:part=np.vstack((part,meet(p[h],p[h+1])))
                yield part

    def paint(self,paths):
        # Depth sort separate arcs so that back filaments pass under front ones.
        pieces=[]
        for xyz,k,w,alpha in paths:
            if alpha<.003:continue
            for arc3 in self.clip(self.camera(xyz)):
                z=float(arc3[:,2].mean())
                pieces.append((z,self.screen(arc3),k,w,alpha))
        for z,pts,k,w,alpha in sorted(pieces,key=lambda s:-s[0]):
            poly(pts.tolist(),k,w*clamp(self.focus/z,.52,3.6),alpha*sm(self.near,290,z))

    def dust(self,xyz,k,size,op):
        p=self.camera(xyz)
        a=self.screen(p)
        for i in np.argsort(-p[:,2]):
            x,y=a[i];z=p[i,2]
            if z<self.near or abs(x)>1050 or abs(y)>650:continue
            disc(x,y,size*self.focus/z,k,0,op*sm(self.near,420,z)*sm(3500,850,z))

def note_trail(t,x,y,width,height,amount,inkcol=K,accent=R):
    """Draw a short excerpt of actual attacks, each with a pitched stem."""
    if amount<.001:return
    line(x-width/2,y,x+width/2,y,inkcol,1.6,amount*.48)
    for age,power,key in recent(75):
        xx=x+width*(.5-age)
        yy=y-height*(key-68)/19
        a=amount*sm(1,.65,age)
        line(xx,y,xx,yy,inkcol,2,a)
        disc(xx,yy,4+power*(5+10*exp(-age*10)),accent if age<.24 else inkcol,0,a)

def orbit_world(q,op,broken=0):
    """The same seven-lobed string instrument is played twice."""
    if op<.002:return
    dolly=sin(pi*sm(1,10,q))**2+.78*sin(pi*sm(11,21,q))**2
    lens=Lens((790*sin(q*.376),-335*cos(q*.49),-1430+dolly*630),
              (125*sin(q*.41),0,15),.18*sin(q*.46)+broken*.6)
    a=np.linspace(0,tau,169)
    paths=[]
    for j in range(18):
        b=q*.75+j*.226
        r=352+10*j+(71+18*S.held)*np.cos(7*a+b)+33*np.sin(3*a-q*.61)
        u=a+.132*q
        z=167*np.sin(4*a-b)+35*(j-8.5)+66*S.melody
        pts=np.column_stack([r*np.cos(u),r*np.sin(u),z])
        col=R if j in (1,2,8,15) else K
        if broken:col=W if j in (0,1,8,9,10,16) else K
        for i in range(7):
            p=pts[24*i:24*i+25]
            if broken:
                ang=i*tau/7+q*.23
                dist=broken*(225+143*sin(b+i))
                p=p+np.array([dist*cos(ang),dist*sin(ang),broken*230*sin(i+q)])
            paths.append((p,col,3.7 if j in (1,8,15) else 2.2,op))
    lens.paint(paths)
    for age,power,note in recent(57):
        phase=(note-60)*pi/6+q*.42
        radius=503+age*250
        v=lens.camera([radius*cos(phase),radius*sin(phase),-146-210*age])
        if v[2]<lens.near:continue
        x,y=lens.screen(v);z=clamp(lens.focus/v[2],.4,2)
        size=(7+14*power)*z
        disc(x,y,size,W if broken else R,0,op*(1-age))
        disc(x,y,size*(1+2*age),K,2,op*(1-age))
