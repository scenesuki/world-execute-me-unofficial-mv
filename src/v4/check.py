"""Inspect decoded exports, including the original audio alignment and seams."""
import os,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
import json
from film import cuts,ROOT,N
os.chdir(ROOT)
def audio(fn):
    return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-xerror','-i',str(fn),'-vn','-ac','1','-ar','12000','-f','f32le','pipe:1']),np.float32)
def test(fn):
    st=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(fn)]))['streams']
    print(fn,[(s['codec_name'],s['duration'],s['start_time'],s['nb_frames']) for s in st])
    assert int(st[0]['nb_frames'])==N and st[0]['avg_frame_rate']=='60/1'
    assert all(abs(float(s['duration'])-N/60)<.001 for s in st)
    pts=np.fromstring(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts_time','-of','csv=p=0',str(fn)]).decode(),sep='\n')
    error=np.max(abs(np.sort(pts)-np.arange(N)/60))
    print('Max timing error',error)
    assert error<.00001,error
    a=audio('music.flac');c=audio(fn)
    for t in [1,29,59,74,110,133,148,162,187,205]:
        z=t*12000
        aa=a[z:z+12000]
        cc=c[z-1024:z+12000+1024]
        val=np.correlate(cc,aa,'valid')
        lag=int(np.argmax(val))-1024
        corr=float(np.corrcoef(aa,c[z+lag:z+lag+12000])[0,1])
        print(t,lag,round(corr,4))
        assert abs(lag)<84 and corr>.975
    w,h=(480,270)
    sel=[1.21,16.25,34.2,41.7,48.77,61.6,74.5,78.97,82.77,86.12,90.23,91.6,97.23,106.04,120.30,136.6,153.61,174.57,189.13,203.07]
    want=[round(t*60) for t in sel]
    mark=[t+i for t in cuts[1:-1] for i in [-3,0,3]]
    frames={}
    dev=[];diff=[];prev=None;older=None;spikes=[]
    with sp.Popen(['ffmpeg','-v','error','-xerror','-i',str(fn),'-an','-vf',f'scale={w}:{h}:flags=area,format=rgb24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=sp.PIPE) as p:
        for i in range(N):
            data=p.stdout.read(3*w*h)
            if len(data)!=3*w*h:raise ValueError(i)
            if i in want or i in mark:frames[i]=Image.frombytes('RGB',(w,h),data)
            x=np.frombuffer(data,np.uint8).reshape(h,w,3)[::5,::5].astype(np.float32)
            dev.append(float(x.std()))
            if prev is not None:diff.append(abs(x-prev).mean())
            if older is not None and min(diff[-1],diff[-2])>22:
                if np.mean(abs(x-older))<.35*min(diff[-1],diff[-2]):spikes.append(i-1)
            older,prev=prev,x
        assert not p.stdout.read() and p.wait()==0
    def spans(x):
        ids=np.nonzero(x)[0]
        return [(round(float(j[0]/60),3),round(float((j[-1]+1)/60),3)) for j in np.split(ids,np.nonzero(np.diff(ids)>1)[0]+1) if len(j)>2]
    print('One-frame discontinuities to inspect',spikes)
    print('Low contrast',spans(np.array(dev)<8))
    print('Holds > 1 second',[s for s in spans(np.array(diff)<.06) if s[1]-s[0]>1])
    if st[0]['width']==1920:
        # A partial render can leave a valid but outdated reel. Compare
        # the decoded shots with fresh source renders at full resolution.
        from make import surface
        from film import render
        pix,surf=surface(1920)
        errors=[]
        for i in want:
            render(surf,i)
            truth=Image.frombytes('RGB',(1920,1080),pix.tobytes(),'raw','BGRX')
            a=np.asarray(truth.resize((w,h),Image.Resampling.BOX),dtype='f')
            errors.append(float(abs(a-np.asarray(frames[i])).mean()))
        print('Peak mean pixel difference vs source',max(errors),'at',want[np.argmax(errors)])
        assert max(errors)<6,errors
        pic=Image.new('RGB',(w*4+15,h*5+18),(24,23,24))
        for i,fr in enumerate(want):pic.paste(frames[fr],((w+3)*(i%4)+3,(h+3)*(i//4)+3))
        pic.save('output/v4/frames.jpg',quality=95,subsampling=0)
        pic=Image.new('RGB',(3*304,len(mark)//3*172),(40,40,40))
        for i,fr in enumerate(mark):pic.paste(frames[fr].resize((300,169)),(304*(i%3),172*(i//3)))
        pic.save('work/v4/joins.jpg',quality=90)
if __name__=='__main__':
    for f in sys.argv[1:] or ['output/v4/world.execute(me).mp4']:test(f)
