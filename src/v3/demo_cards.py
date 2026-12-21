"""Standalone cut-card study. Run python src/v3/demo_cards.py [--sheet].

Only the twelve attacks change. Keep the handles from the V3 preview and
encode the uninterrupted 18 s excerpt directly from the original song.
"""
import argparse
from functools import lru_cache
import os
from pathlib import Path
import subprocess as sp

from drawing import ROOT, S, C, FPS, sk, bg, box, disc, line, path, tr, clip
from make import surface
from score import STRIKES, KEYS
from PIL import Image, ImageFilter

PREVIEW = ROOT / 'output/v3/world.execute(me)-720p.mp4'
OUT = ROOT / 'output/demos'
START, END = 146, 164
CUTS = tuple(round((s-START)*FPS) for s in (*STRIKES, KEYS['count']))
BLACK, PAPER, RED = 0x0E0D0F, 0xFFF8E5, 0xF13421
ORDINAL = ('一','二','三','四','五','六','七','八','九','十','十一','十二')


@lru_cache(None)
def face(name):
    if name == 'mincho':
        style = sk.FontStyle(900, 5, sk.FontStyle.kUpright_Slant)
        font = sk.FontMgr.RefDefault().matchFamilyStyle('Noto Serif SC',style)
    else:
        font = sk.Typeface.MakeFromFile(str(Path(os.environ['WINDIR'])/'Fonts'/name))
    if font is None:
        raise RuntimeError(f'Missing typeface {name}')
    return sk.Font(font,512)


@lru_cache(None)
def setting(text,name,space):
    font = face(name)
    ids = font.textToGlyphs(text)
    if not all(ids):
        raise ValueError(f'Missing character in {name} / {text}')
    p = sk.Path()
    x = 0
    for shape,width in zip(font.getPaths(ids),font.getWidths(ids)):
        if shape is not None:
            p.addPath(shape,x,0)
        x += width+space
    return p,p.computeTightBounds()


def typebox(s,x,y,w,h,color,font='mincho',space=-18):
    # Align ink bounds rather than em boxes. Keep the thin horizontal strokes.
    p,ink = setting(s,font,space)
    with tr(x,y,0,w/ink.width(),h/ink.height()):
        C.translate(-ink.left(),-ink.top())
        path(p,color)


def latin(x,y,w,h,color,s='EXECUTION'):
    typebox(s,x,y,w,h,color,'BOD_CB.TTF',-4)


def card(n,second=False):
    k,p,r = BLACK,PAPER,RED
    num = '第'+ORDINAL[n-1]+'次'
    bg(k)
    if n == 1:
        typebox(num,96,73,554,172,p)
        latin(99,273,531,81,r)
        typebox('執行',665,116,1177,870,p)
        # A cut travelling down the same diagonal as the split meridian.
        line(1082,-17,1480,1097,k,23)
        line(1082,-17,1480,1097,r,8)
    elif n == 2:
        typebox('複製',87,62,972,434,p)
        typebox('複製',861,584,972,434,r)
        typebox(num,1098,310,448,176,p)
        latin(338,595,490,106,p)
    elif n == 3:
        bg(p)
        with tr(92,1007,-90):
            latin(0,0,931,254,k)
        typebox('旋轉',438,191,1292,805,k)
        typebox(num,450,70,286,100,k)
        disc(1686,123,66,r)
    elif n == 4:
        bg(p)
        typebox(num,67,70,486,149,k)
        typebox('壓縮',619,50,1229,182,r)
        latin(73,291,1774,704,k)
    elif n == 5:
        bg(r)
        for top,base,ink in ((0,r,k),(540,k,r)):
            with tr():
                clip(0,top,1920,540)
                bg(base)
                typebox('反相',75,82,1289,916,ink)
                with tr(1841,76,90):
                    latin(0,0,928,329,p)
        for i,ch in enumerate(num):
            typebox(ch,1387,382+107*i,100,93,p)
    elif n == 6:
        for i,(a,b) in enumerate(((0,366),(366,628),(628,1080))):
            with tr():
                clip(0,a,1920,b-a)
                x = [0,116,-58][i] if second else [0,35,-20][i]
                typebox('破碎',184+x,55,1536,965,p)
        box(0,459,1920,161,k)
        typebox(num,128,482,393,116,r)
        latin(748,478,1028,122,p)
    elif n == 7:
        bg(p)
        typebox('刪除',84,75,975,913,k)
        typebox(num,1107,551,462,156,k)
        latin(1114,756,697,213,k)
        if second:
            box(1089,742,738,245,k)
            line(1098,855,1819,855,r,11)
        else:
            line(1098,855,1819,855,r,11)
    elif n == 8:
        # Each nested title keeps the mark left by the previous deletion.
        for i in range(5 if second else 3):
            size = .506**i
            with tr(1844*(1-size),1006*(1-size),0,size):
                typebox('遞迴',80,68,771,925,p)
                typebox(num,887,69,377,132,r)
                latin(883,248,955,185,p)
                line(865,325,1854,325,r,13)
    elif n == 9:
        with tr(960,540,0,.46 if second else 1):
            typebox('坍縮',-396,-327,792,473,p)
            typebox(num,-389,179,277,99,r)
            latin(-90,179,480,98,p)
    elif n == 10:
        bg(r)
        for j in range(-1,6):
            latin(-170+98*(j%2),j*222-9,2152,209,0xB41B14)
        typebox('覆寫',97,65,1254,944,k)
        typebox(num,1391,616,409,154,p)
        latin(1396,808,411,118,p)
    elif n == 11:
        typebox(num,1416,659,211,66,r)
        typebox('清空',1410,745,373,183,p)
        latin(1410,951,370,51,p)
    elif n == 12:
        if not second:
            typebox('執行',79,65,1759,772,r)
            typebox(num,91,869,512,143,p)
            latin(690,874,1142,135,p)
        else:
            typebox('(me)',691,416,538,248,p,'BOD_BI.TTF',0)
    else:
        raise ValueError(n)


def paint(n,second=False):
    pixels,s = surface(1920)
    S.canvas = s.getCanvas()
    card(n,second)
    img = Image.frombytes('RGB',(1920,1080),pixels.tobytes(),'raw','BGRX')
    img = img.resize((1280,720),Image.Resampling.LANCZOS)
    # A little optical softness at the type edges without softening the cuts.
    return Image.blend(img,img.filter(ImageFilter.GaussianBlur(1.65)),.13)


def sheet():
    board = Image.new('RGB',(1608,1215),(49,46,45))
    for i in range(12):
        still = paint(i+1,i in (5,7))
        board.paste(still.resize((532,299),Image.Resampling.LANCZOS),
                    ((i%3)*538,(i//3)*305))
    board.save(OUT/'execution-cards.jpg',quality=96,subsampling=0)


def excerpt():
    # Five of the cards have a second, held exposure. No dissolves.
    cuts = {f:(i,False) for i,f in enumerate(CUTS[:-1],1)}
    for n in (6,7,8,9,12):
        start,end = CUTS[n-1:n+1]
        cuts[start+round((end-start)*(.58 if n==12 else .5))] = (n,True)
    for f in range(CUTS[0],CUTS[-1]):
        if f in cuts:
            data = paint(*cuts[f]).tobytes()
        yield data


def movie():
    start,end = CUTS[0],CUTS[-1]
    dest = OUT/'execution-cards.mp4'
    graph = (
        '[0:v]split=2[a][b];'
        f'[a]trim=end_frame={start},setpts=PTS-STARTPTS[before];'
        f'[b]trim=start_frame={end}:end_frame={(END-START)*FPS},setpts=PTS-STARTPTS[after];'
        '[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,'
        'noise=alls=4:allf=t+u:all_seed=73,setsar=1[cards];'
        '[before][cards][after]concat=n=3:v=1:a=0[out]'
    )
    cmd = ['ffmpeg','-v','error','-xerror','-y','-ss',str(START),'-t',str(END-START),
           '-i',str(PREVIEW),'-f','rawvideo','-pixel_format','rgb24','-s','1280x720',
           '-framerate',str(FPS),'-i','pipe:0','-ss',str(START),'-t',str(END-START),
           '-i',str(ROOT/'music.flac'),'-filter_complex',graph,'-map','[out]','-map','2:a',
           '-r',str(FPS),'-c:v','libx264','-threads','6','-preset','veryfast','-crf','15',
           '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
           '-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)]
    with sp.Popen(cmd,stdin=sp.PIPE,bufsize=4*1024*1024) as encoder:
        for data in excerpt():
            encoder.stdin.write(data)
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError('Failed to encode study')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sheet',action='store_true',help='Only draw the twelve title cards')
    args = parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    sheet()
    if not args.sheet:
        movie()
