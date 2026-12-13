"""Extract four frame-aligned studies from the finished master and the FLAC."""
from drawing import ROOT, FPS
import subprocess as sp
import argparse

STUDIES={'dizzy':(44,59),'ideal-world':(59,74),'execution':(147,162),'collapse':(162,188)}
OUT=ROOT/'output/v3'

def audition(cpu=False):
    target=OUT/'studies'
    target.mkdir(parents=True,exist_ok=True)
    codec=['libx264','-crf','17','-threads','4'] if cpu else ['h264_nvenc','-preset','p5','-rc','vbr','-cq','20','-b:v','0']
    for name,(start,end) in STUDIES.items():
        args=['ffmpeg','-v','error','-xerror','-y','-ss',str(start),'-i',str(OUT/'world.execute(me).mp4'),
              '-ss',str(start),'-i',str(ROOT/'music.flac'),'-t',str(end-start),
              '-map','0:v','-map','1:a','-filter_threads','2','-vf','scale=1280:720:flags=lanczos',
              '-c:v']+codec+['-c:a','aac','-b:a','256k','-movflags','+faststart',str(target/(name+'.mp4'))]
        sp.run(args,check=True)
        print(name,(end-start)*FPS,'frames requested',flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--cpu',action='store_true')
    audition(p.parse_args().cpu)
