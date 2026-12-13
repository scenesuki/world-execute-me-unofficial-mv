"""A title still using the same projected knot and lettering as the film."""
from make import surface,m
from PIL import Image
def cover():
    pix,s=surface(1920)
    m.C=s.getCanvas()
    m.C.translate(960,540)
    m.hit=.5;m.pulse=.34
    W,K,R=m.W,m.K,m.R
    m.bg(W)
    for y in [-468,468]:
        for x in [-887,887]:m.cross(x,y,13,K,2.5)
    with m.tr(487,4,19,.89):
        m.disc(0,0,410,K,1.6)
        m.ticks(0,0,419,136,K,.4,16,2)
        m.ticks(0,0,476,48,R,.6,15,3)
        m.line(-419,0,419,0,K,1.5)
        m.line(0,-482,0,482,K,1.5)
        m.wire(5.3,413,K,R,n=188,thick=82)
    m.txt('MILI',-816,-402,41,K,'a',align=-1,tracking=37)
    m.line(-593,-399,-148,-399,K,2)
    m.star(-98,-399,31,R,9,.34)
    m.txt('world.',-820,-217,197,K,'b',align=-1,width=766)
    m.txt('execute',-824,28,222,K,'a',align=-1,width=834)
    m.txt('(me);',-807,301,188,R,'m',align=-1,width=611)
    m.C.resetMatrix()
    m.C.drawImage(m.stock(1920,1080),0,0)
    (m.ROOT/'output/v1').mkdir(parents=True,exist_ok=True)
    Image.frombytes('RGB',(1920,1080),pix.tobytes(),'raw','BGRX').save('output/v1/cover.png')
if __name__=='__main__':cover()
