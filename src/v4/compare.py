"""Side-by-side viewer. Both films share a frame clock. Audio is copied once."""
from drawing import ROOT, W, K, R, S, C, txt, disc, box
from make import surface
from PIL import Image
import subprocess as sp
def compare():
    if not (ROOT/'output/v3/world.execute(me)-720p.mp4').exists():
        print('V3 preview unavailable, skipping comparison.')
        return
    pix,s=surface(1920)
    S.canvas=s.getCanvas()
    S.canvas.clear(0xff000000|K)
    for i in range(2):
        x=i*960
        disc(x+44,39,9,R if i else W)
        txt('V4.0' if i else 'V3.0',x+72,39,26,W,'m',align=-1)
        txt('world.execute(me);',x+920,39,21,W,'m',align=1)
        box(x+1,76,958,4,R if i else W)
    head=ROOT/'work/v4/header.png'
    head.parent.mkdir(parents=True,exist_ok=True)
    Image.frombytes('RGB',(1920,1080),pix.tobytes(),'raw','BGRX').crop((0,0,1920,80)).save(head)
    args=['ffmpeg','-loglevel','error','-xerror','-y',
        '-i',str(ROOT/'output/v3/world.execute(me)-720p.mp4'),
        '-i',str(ROOT/'output/v4/world.execute(me)-720p.mp4'),'-i',str(head),
        '-filter_complex_threads','4','-filter_complex',
        '[0:v]scale=960:540:flags=lanczos[l];[1:v]scale=960:540:flags=lanczos[r];'
        '[l][r]hstack,pad=1920:620:0:80[screen];[screen][2:v]overlay=0:0:repeatlast=1,format=yuv420p[mv]',
        '-map','[mv]','-map','1:a','-c:a','copy','-c:v','h264_nvenc','-preset','p4','-rc','vbr','-cq','22',
        '-b:v','4700k','-maxrate','8600k','-bufsize','14000k','-g','120','-movflags','+faststart',str(ROOT/'output/v4/compare.mp4')]
    sp.run(args,check=True)
if __name__=='__main__':compare()
