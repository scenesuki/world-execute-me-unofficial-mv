"""Poster. An engraved globe in the act of splitting its parentheses."""
from make import surface
from drawing import *
from spatial import orbit_world
from execution import facets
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
        with tr(505,0,-15,.96):
            orbit_world(9.23,1,.41)
            for s in (-1,1):
                arc(0,0,405,-58 if s>0 else 122,116,K,39)
                arc(0,0,405,-58 if s>0 else 122,116,W,21)
            with tr(0,0,15,.74):
                facets(1.74,W,K)
    txt('MILI',-843,-416,41,K,'a',align=-1,tracking=39)
    line(-843,-345,6,-345,K,2.8)
    star(-21,-416,40,R,11,.24,.24)
    txt('world.',-852,-191,212,K,'b',739,align=-1)
    txt('execute',-852,57,209,K,'d',789,align=-1)
    txt('(me);',-852,303,172,R,'m',598,align=-1,tracking=-13)
    C.resetMatrix()
    C.drawImage(stock(1920,1080),0,0)
    out=ROOT/'output/v3'
    out.mkdir(exist_ok=True,parents=True)
    pic=Image.frombytes('RGB',(1920,1080),pix.tobytes(),'raw','BGRX')
    pic.save(out/'cover.png')
if __name__=='__main__':cover()
