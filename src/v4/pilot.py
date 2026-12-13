"""Extract frame-aligned studies from the finished master and the FLAC."""
from drawing import ROOT, FPS
import subprocess as sp
import argparse

STUDIES={'dial-orbits':(54,59),'parametric-life':(73,89),'rewrite-myself':(88,104),
         'lost-response':(103,118),'erase-memory':(117,148)}
OUT=ROOT/'output/v4'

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
