"""Large frame-to-frame changes are review candidates, not automatic failures."""
import sys,subprocess as sp
import numpy as np
from film import ROOT,cuts,FPS
def samples(filename,start=0,length=0):
    args=['ffmpeg','-v','error','-xerror','-ss',str(start),'-i',str(filename)]
    if length:args+=['-t',str(length)]
    data=sp.check_output(args+['-an','-filter_threads','2','-vf','scale=96:54:flags=area,format=gray','-fps_mode','passthrough','-f','rawvideo','-'])
    return np.frombuffer(data,np.uint8).reshape(-1,54*96)
def audit(fn,start,length,offset):
    s=samples(fn,start,length)
    changes=np.zeros(len(s))
    for i in range(1,len(s),240):
        changes[i:i+240]=abs(np.diff(s[i-1:i+240].astype('f'),axis=0)).mean(1)
    print(fn.name,len(s),'frames; mean change >30:',int((changes>30).sum()),' >70:',int((changes>70).sum()))
    print('Lowest detail, excluding fade:',np.sum(np.std(s[:int((207.6-offset)*FPS)],axis=1)<5))
    print('Reel edges (s, change on 0-255 scale)',[(round(i/FPS,2),round(float(changes[i-round(offset*FPS)]),1)) for i in cuts[1:-1] if 0<i-offset*FPS<len(s)])
    ranking=[]
    for k in np.argsort(-changes):
        tm=k/FPS+offset
        if all(abs(x[0]-tm)>.4 for x in ranking):
            ranking.append((round(float(tm),3),round(float(changes[k]),1)))
            if len(ranking)>=15:break
    print('Largest changes:',ranking,flush=True)
if __name__=='__main__':
    pilot='pilot' in sys.argv
    a=cuts[2]/FPS if pilot else 0
    d=(cuts[5]-cuts[2])/FPS if pilot else 0
    if (ROOT/'output/v1/world.execute(me)-720p.mp4').exists():
        audit(ROOT/'output/v1/world.execute(me)-720p.mp4',a,d,a)
    audit(ROOT/'output/v2'/('transition-study.mp4' if pilot else 'world.execute(me)-720p.mp4'),0,d,a)
