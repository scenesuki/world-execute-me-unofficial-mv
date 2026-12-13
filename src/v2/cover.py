"""Print-ready 16:9 title still using both intact and fractured orbits."""
from make import surface
from drawing import *
from rupture import collapse
from PIL import Image
def cover():
    pix,surface_=surface(1920)
    S.canvas=surface_.getCanvas()
    C.translate(960,540)
    S.hit=.5;S.pulse=.34
    bg(W)
    with tr():
        # Print the climactic world through a cut in the sheet.
        C.clipPath(sk.Path.Polygon([(-27,550),(351,-550),(972,-550),(972,550)],True))
        with tr(450,-5,18,.64):collapse(364.37,lettering=False)
    with tr(166,-8,19):
        line(0,-600,0,600,K,6)
        line(-13,-600,-13,600,R,2)
    txt('MILI',-824,-402,39,K,'a',align=-1,tracking=37)
    line(-600,-401,-43,-401,K,2.7)
    star(2,-401,29,R,9,.34)
    txt('world.',-836,-222,189,K,'b',align=-1,width=764)
    txt('execute',-824,26,212,K,'a',align=-1,width=834)
    txt('(me);',-822,288,179,R,'m',align=-1,width=586)
    C.resetMatrix()
    C.drawImage(stock(1920,1080),0,0)
    (ROOT/'output/v2').mkdir(exist_ok=True,parents=True)
    Image.frombytes('RGB',(1920,1080),pix.tobytes(),'raw','BGRX').save(ROOT/'output/v2/cover.png')
if __name__=='__main__':cover()
