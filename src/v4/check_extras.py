"""Confirm the sample edits and both sides of the comparison after encoding."""
import json
import subprocess as sp
import numpy as np
from drawing import ROOT,FPS,N
from pilot import OUT,STUDIES
from check import audio

def frames(fn,w,h,n):
    info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(fn)]))['streams']
    v,a=info
    assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(w,h,'60/1',n)
    assert a['codec_name']=='aac'
    assert all(abs(float(s['duration'])-n/FPS)<.002 for s in info)
    sp.run(['ffmpeg','-v','error','-xerror','-i',str(fn),'-f','null','-'],check=True)

def sample(fn,t,side=None):
    crop='' if side is None else f'crop=960:540:{side*960}:80,'
    raw=sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(fn),'-an','-frames:v','1',
                         '-vf',crop+'scale=160:90:flags=area,format=gray','-f','rawvideo','-'])
    assert len(raw)==160*90
    return np.frombuffer(raw,np.uint8).astype('f')

def check():
    source=audio(ROOT/'music.flac')
    master=OUT/'world.execute(me).mp4'
    for name,(start,end) in STUDIES.items():
        fn=OUT/'studies'/(name+'.mp4')
        frames(fn,1280,720,(end-start)*FPS)
        track=audio(fn)
        corr=np.corrcoef(source[(start+1)*12000:(start+3)*12000],track[12000:36000])[0,1]
        diff=max(np.mean(abs(sample(master,t)-sample(fn,t-start))) for t in (start+1,end-1))
        print(name,'audio',round(corr,5),'picture error',round(float(diff),3),flush=True)
        assert corr>.975 and diff<4
    fn=OUT/'compare.mp4'
    if not fn.exists():raise FileNotFoundError(fn)
    frames(fn,1920,620,N)
    for side,version in enumerate(('v3','v4')):
        video=ROOT/'output'/version/'world.execute(me)-720p.mp4'
        error=max(np.mean(abs(sample(fn,t,side)-sample(video,t))) for t in (49,55.75,74.5,90.23,91.6,105.46,109.14,149,174))
        print(version,'picture error',round(float(error),3))
        assert error<4
if __name__=='__main__':check()
