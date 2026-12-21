"""24 locked-off title cards. Run python src/v3/demo_stills.py [--sheet]."""
import argparse
import subprocess as sp

from demo_cards import (ROOT, OUT, PREVIEW, FPS, START, END, CUTS, typebox,
                        S, surface, bg, tr)
from PIL import Image, ImageFilter

INK, CHALK, SCARLET = 0x070607, 0xFFFDF3, 0xE82719
NUMBERS = '壱 弐 参 四 伍 六 七 八 九 拾 拾壱 拾弐'.split()
DEST = OUT / 'execution-stills'
BEATS = [i for a,b in zip(CUTS,CUTS[1:]) for i in (a,(a+b+1)//2)]+[CUTS[-1]]


def jp(s,x,y,w,h,color=CHALK,spacing=-21):
    typebox(s,x,y,w,h,color,'mincho',spacing)


def en(s,x,y,w,h,color=CHALK,font='timesbd.ttf',spacing=-15):
    typebox(s,x,y,w,h,color,font,spacing)


def call(n):
    """First beat of each pair. The command changes character at the midpoint."""
    number = '第'+NUMBERS[n-1]+'回'
    word = '実行' if n<=6 else '執行'
    if n==1:
        jp(number,90,68,600,192)
        jp(word,716,254,1115,747)
        en('EXECUTION',94,287,590,78)
    elif n==2:
        jp(number,1370,68,460,126)
        jp(word,81,202,1755,545)
        en('EXECUTION',87,775,1176,209)
    elif n==3:
        jp(number,131,102,593,190)
        for i,c in enumerate(word):
            jp(c,1336,76+468*i,437,447)
        en('EXECUTION',133,324,1008,356)
    elif n==4:
        jp(number,113,756,555,215)
        jp(word,723,62,1059,906)
    elif n==5:
        bg(CHALK)
        jp(number,90,71,440,140,INK)
        en('EXECUTION',81,250,1749,479,INK)
        jp(word,1330,761,507,247,INK)
    elif n==6:
        jp(number,1408,77,405,147)
        jp(word[0],95,78,798,759)
        jp(word[1],1049,268,751,730)
        en('EXECUTION',110,880,759,106)
    elif n==7:
        # Match the bottom-right glyph without animating either plate.
        jp(word[0],95,78,798,759,SCARLET)
        jp(word[1],1049,268,751,730)
        jp(number,1408,77,405,147)
        en('EXECUTION',110,880,759,106)
    elif n==8:
        jp(number,91,78,507,164)
        en('EXECUTION',98,298,576,110)
        jp(word,747,79,1079,924)
    elif n==9:
        jp(number,86,68,523,162)
        en('EXECUTION',89,248,529,80)
        jp(word,1394,723,425,284)
    elif n==10:
        bg(SCARLET)
        jp(number,96,71,356,108,INK)
        jp(word,86,198,1738,807,INK)
    elif n==11:
        jp(number,1017,639,454,119)
        jp(word,1508,630,304,311)
        en('EXECUTION',1022,792,442,140)
    elif n==12:
        jp(number,84,68,701,160)
        jp(word,85,260,1754,747,SCARLET)
        en('EXECUTION',1058,118,774,108)


def answer(n):
    """Second beat. No names of effects, intermediary poses or crossfades."""
    if n==1:
        en('world.',86,651,903,340)
    elif n==2:
        en('execute',516,71,1323,500)
    elif n==3:
        en('(me);',760,428,401,214,font='timesbi.ttf')
    elif n==4:
        en('world.execute(me);',80,393,1758,295)
    elif n==5:
        bg(CHALK)
        jp('世界',102,81,1207,926,INK)
        en('WORLD',1345,828,484,167,INK)
    elif n==6:
        jp('私',96,74,729,919)
        en('me',860,74,191,105,font='timesbi.ttf')
    elif n==7:
        jp('あなた',538,664,1289,338)
        en('you',1525,454,296,171,font='timesbi.ttf')
    elif n==8:
        en('EXECU',78,75,1749,431)
        en('TION',641,540,1185,458)
    elif n==9:
        en('EXECUTION',646,498,628,83)
    elif n==10:
        bg(SCARLET)
        en('EXECUTION',82,71,1752,934,INK,'BOD_CB.TTF',-6)
    elif n==11:
        en('world.execute(   );',126,482,1668,167,spacing=0)
    elif n==12:
        en('(me)',776,446,368,188,font='timesbi.ttf')


def still(i):
    pix,s = surface(1920)
    S.canvas = s.getCanvas()
    bg(INK)
    (answer if i%2 else call)(i//2+1)
    img = Image.frombytes('RGB',(1920,1080),pix.tobytes(),'raw','BGRX')
    img = img.resize((1280,720),Image.Resampling.LANCZOS)
    return Image.blend(img,img.filter(ImageFilter.GaussianBlur(2.1)),.14)


def render(frames,handles):
    # Constant-QP all-intra encoding makes repetitions pixel identical on decode.
    first,last = BEATS[0],BEATS[-1]
    size = last-first
    inputs = ['-f','rawvideo','-pixel_format','rgb24','-s','1280x720',
              '-framerate',str(FPS),'-i','pipe:0']
    graph = '[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1'
    target = DEST.with_suffix('.mp4')
    start = START+first/FPS
    if handles:
        target = DEST.with_name(DEST.name+'-context.mp4')
        start = START
        size = (END-START)*FPS
        inputs += ['-ss',str(start),'-t',str(size/FPS),'-i',str(PREVIEW)]
        graph += (f'[cards];[1:v]split[a][b];'
                  f'[a]trim=end_frame={first},setpts=PTS-STARTPTS[pre];'
                  f'[b]trim=start_frame={last},setpts=PTS-STARTPTS[post];'
                  '[pre][cards][post]concat=n=3:v=1:a=0')
    audio = 2 if handles else 1
    cmd = ['ffmpeg','-v','error','-xerror','-y',*inputs,'-ss',str(start),
           '-t',str(size/FPS),'-i',str(ROOT/'music.flac'),
           '-filter_complex',graph+'[out]','-map','[out]','-map',f'{audio}:a',
           '-r',str(FPS),'-c:v','libx264','-threads','6','-preset','veryfast',
           '-qp','17','-g','1','-pix_fmt','yuv420p','-colorspace','bt709',
           '-color_trc','bt709','-color_primaries','bt709','-c:a','aac',
           '-b:a','256k','-movflags','+faststart',str(target)]
    with sp.Popen(cmd,stdin=sp.PIPE,bufsize=4*1024*1024) as pipe:
        for img,left,right in zip(frames,BEATS,BEATS[1:]):
            raw = img.tobytes()
            for _ in range(right-left):
                pipe.stdin.write(raw)
        pipe.stdin.close()
        if pipe.wait():
            raise RuntimeError(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sheet',action='store_true')
    args = parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    frames = [still(i) for i in range(24)]
    board = Image.new('RGB',(1612,1370),(57,56,56))
    for i,img in enumerate(frames):
        board.paste(img.resize((400,225),Image.Resampling.LANCZOS),
                    (404*(i%4),229*(i//4)))
    board.save(DEST.with_suffix('.jpg'),quality=96,subsampling=0)
    if not args.sheet:
        render(frames,False)
        render(frames,True)


if __name__=='__main__':
    main()
