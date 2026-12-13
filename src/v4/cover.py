"""V4 key art. The sliced portrait revolves toward the call."""
from make import surface
from interlude import likeness
from drawing import *
from PIL import Image

def cover():
    pix,surface_=surface(1920)
    S.canvas=surface_.getCanvas()
    C.translate(960,540)
    bg(W)
    with tr():
        bevel=sk.Path.Polygon([(-78,590),(116,-580),(990,-580),(990,590)],True)
        C.clipPath(bevel,doAntiAlias=True)
        bg(R)
        with tr(497,-12,5):
            for j in range(-9,10):
                with tr(0,0,-33+1.7*j):
                    oval(0,0,624,291+j*7,W,2,.74)
            with tr(21,0,0,1.26):likeness(7.18,1,False,K,W)
            with tr(0,0,-33):
                for j in range(5):
                    arc(0,0,464+19*j,81,91,K,2.8)
                disc(0,477,25,K)
                disc(0,477,13,W)
            disc(-424,100,18,W)
            disc(-424,100,26,W,2)
    txt('MILI',-843,-416,41,K,'a',align=-1,tracking=39)
    line(-843,-345,6,-345,K,2.8)
    star(-21,-416,40,R,11,.24,.24)
    txt('world.',-852,-191,212,K,'b',739,align=-1)
    txt('execute',-852,57,209,K,'d',789,align=-1)
    txt('(me);',-852,303,172,R,'m',598,align=-1,tracking=-13)
    C.resetMatrix()
    C.drawImage(stock(1920,1080),0,0)
    out=ROOT/'output/v4'
    out.mkdir(exist_ok=True,parents=True)
    pic=Image.frombytes('RGB',(1920,1080),pix.tobytes(),'raw','BGRX')
    pic.save(out/'cover.png')
if __name__=='__main__':cover()
