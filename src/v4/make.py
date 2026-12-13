"""Offline stage, inspection sheets, independent H264 reels, gapless audio mux."""
import film as m
import argparse, subprocess as sp, sys, time, os, concurrent.futures
from PIL import Image,ImageDraw
import numpy as np
from pathlib import Path
os.chdir(m.ROOT)
def surface(w):
    h=w*9//16
    pix=np.zeros((h,w,4),dtype='uint8')
    return pix,m.sk.Surface.MakeRasterDirect(m.sk.ImageInfo.MakeN32Premul(w,h),pix)
def sheet(times,name,w,cols=4):
    pix,s=surface(w)
    h=w*9//16
    pic=Image.new('RGB',((w+3)*cols-3,(h+21)*((len(times)+cols-1)//cols)),(46,46,46))
    d=ImageDraw.Draw(pic)
    for j,sec in enumerate(times):
        i=min(m.N-1,max(0,round(sec*60)))
        m.render(s,i)
        f=Image.frombytes('RGB',(w,h),pix.tobytes(),'raw','BGRX')
        x,y=j%cols*(w+3),j//cols*(h+21)
        pic.paste(f,(x,y));d.text((x+4,y+h+2),f'{i/60:.2f} s  /  {((i/60-m.START)/m.B):.1f} beats',fill=(255,245,225))
    pic.save('work/v4/'+name+'.jpg',quality=95,subsampling=0)
def reel(j,cpu):
    t=time.time()
    a,z=m.cuts[j:j+2]
    pix,s=surface(1920)
    file=f'work/v4/reel{j:02d}.mp4'
    part=file+'.tmp.mp4'
    codec=(['libx264','-threads','4','-preset','fast','-crf','15'] if cpu else
           ['h264_nvenc','-preset','p5','-rc','vbr','-cq','15','-b:v','0','-bf','3','-multipass','qres'])
    args=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080',
          '-framerate','60','-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
          '-filter_threads','2','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v']+codec+['-g','120','-video_track_timescale','60000',part]
    with sp.Popen(args,stdin=sp.PIPE,bufsize=8388608) as enc:
        for i in range(a,z):
            m.render(s,i)
            enc.stdin.write(memoryview(pix).cast('B'))
        enc.stdin.close()
        if enc.wait():raise RuntimeError(file)
    os.replace(part,file)
    print(f'Reel {j:02d}  {z-a} frames  {(z-a)/(time.time()-t):.1f} fps',flush=True)
def finish():
    pending=list(Path('work/v4').glob('reel*.mp4.tmp.mp4'))
    if pending:
        raise RuntimeError(f'Unfinished reels: {pending}. Finish rendering before muxing.')
    # exact duration lines prevent a one-millisecond drift per intermediate file
    parts=[]
    for i,(a,z) in enumerate(zip(m.cuts,m.cuts[1:])):
        f=f'reel{i:02d}.mp4'
        actual=int(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0','work/v4/'+f]))
        assert actual==z-a,(f,actual,z-a)
        parts.append("file '"+f+"'\nduration %.9f\n"%((z-a)/60))
    Path('work/v4/sequence.txt').write_text(''.join(parts),encoding='ascii')
    sp.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','work/v4/sequence.txt','-i','music.flac',
            '-map','0:v','-map','1:a','-c:v','copy','-video_track_timescale','60000','-c:a','aac','-b:a','320k','-movflags','+faststart',
            '-metadata','title=world.execute(me);','-metadata','artist=Mili','output/v4/world.execute(me).mp4'],check=True)
def preview():
    sp.run(['ffmpeg','-hide_banner','-loglevel','error','-xerror','-y','-i','output/v4/world.execute(me).mp4','-i','music.flac',
            '-map','0:v','-map','1:a','-vf','scale=1280:720:flags=lanczos','-c:v','h264_nvenc','-preset','p6','-rc','vbr',
            '-b:v','3300k','-maxrate','6500k','-bufsize','13000k','-cq','23','-rc-lookahead','24','-bf','3','-spatial-aq','1',
            '-aq-strength','5','-g','120','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',
            'output/v4/world.execute(me)-720p.mp4'],check=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['sheet','beats','render','mux','audio','preview'])
    p.add_argument('items',nargs='*',type=float)
    p.add_argument('--width',type=int,default=416)
    p.add_argument('--cols',type=int,default=4)
    p.add_argument('--name',default='test')
    p.add_argument('--cpu',action='store_true')
    p.add_argument('--jobs',type=int,default=3)
    a=p.parse_args()
    Path('work/v4').mkdir(parents=True,exist_ok=True)
    Path('output/v4').mkdir(parents=True,exist_ok=True)
    if a.command=='audio':m.prep_audio()
    # Rebuild the score once before starting parallel render processes.
    if a.command=='render':m.features()
    if a.command in ('sheet','beats'):
        sheet([v*m.B+m.START if a.command=='beats' else v for v in a.items],a.name,a.width,a.cols)
    elif a.command=='render':
        with concurrent.futures.ProcessPoolExecutor(a.jobs) as pool:
            tasks=[pool.submit(reel,int(j),a.cpu) for j in (a.items or range(len(m.cuts)-1))]
            for f in concurrent.futures.as_completed(tasks):f.result()
    elif a.command=='mux':finish()
    elif a.command=='preview':preview()
