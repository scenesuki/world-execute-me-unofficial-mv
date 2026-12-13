"""Audition the 45-second transition study, with its corresponding excerpt of audio."""
from film import *
import subprocess as sp
def audition():
    work=ROOT/'work/v2'
    (work/'pilot.txt').write_text(''.join(f"file 'reel{i:02d}.mp4'\nduration {(cuts[i+1]-cuts[i])/FPS:.9f}\n" for i in [2,3,4]))
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(work/'pilot.txt'),'-ss',str(cuts[2]/FPS),'-i',str(ROOT/'music.flac'),
            '-t',str((cuts[5]-cuts[2])/FPS),'-filter_threads','2','-vf','scale=1280:720:flags=lanczos','-map','0:v','-map','1:a',
            '-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq','20','-b:v','0','-c:a','aac','-b:a','256k','-movflags','+faststart',str(ROOT/'output/v2/transition-study.mp4')],check=True)
if __name__=='__main__':audition()
