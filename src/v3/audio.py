"""Analysis for the local FLAC. One row per film frame, centred on its PTS."""
import numpy as np
import subprocess as sp
from drawing import ROOT,N
from score import NOTES, analyse
DATA=ROOT/'work/v3/bands.npy'
def prep_audio():
    DATA.parent.mkdir(exist_ok=True,parents=True)
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(ROOT/'music.flac'),'-ac','1','-ar','24000','-f','f32le','-'])
    clips=np.lib.stride_tricks.sliding_window_view(np.pad(np.frombuffer(raw,np.float32),1200),2400)[::400][:N]
    spectrum=[]
    bands=[]
    for part in np.array_split(clips,45):
        ft=abs(np.fft.rfft(part*np.hanning(2400)))
        spectrum.append(ft[:,:360].astype("f"))
        edges=[1,13,33,135,315,720,1125]
        # spectral crest in the melodic register, not a vocal transcription
        pitch=np.log2(np.maximum(1,np.argmax(ft[:,21:106],axis=1)+21)/21)/2.34
        flux=np.log1p(ft[:,12:820]*.4)
        bands.append((np.column_stack([np.linalg.norm(ft[:,l:r],axis=1) for l,r in zip(edges,edges[1:])]),pitch,flux.astype('f')))
    z=np.concatenate([k[0] for k in bands])
    z=np.minimum(z/np.percentile(z,98,axis=0),1.3)
    z=np.stack([np.convolve(c,[.08,.22,.4,.22,.08],'same') for c in z.T],1)
    flux=np.concatenate([k[2] for k in bands])
    attacks=np.maximum(0,np.diff(flux,axis=0,prepend=flux[:1])).mean(1)
    attacks=np.clip(attacks/np.percentile(attacks,98),0,1)
    tone=np.convolve(np.concatenate([k[1] for k in bands]),np.hanning(19)/9,'same')
    analyse(np.concatenate(spectrum))
    np.save(DATA,np.column_stack([z,attacks,tone]))
if __name__=='__main__':prep_audio()
