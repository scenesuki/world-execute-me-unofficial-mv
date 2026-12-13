"""Frame-addressable event score. Seconds are measured against music.flac."""
from functools import lru_cache
import numpy as np
from drawing import ROOT, N, FPS, START, B, S

NOTES = ROOT / 'work/v4/notes.npy'
# Manually chosen musical accents. The animation samples continuous beat time
# between these anchors, including through the six counted syllables.
STRIKES = (147.567,148.500,149.417,150.367,151.267,152.200,
           153.117,154.033,154.983,155.883,156.800,157.733)
KEYS = {'eye':47.750, 'spiral':48.683, 'blink':49.583, 'dial':50.533,
        'orbits':59.300, 'leave':110.533, 'exception':132.683,
        'count':158.650, 'release':162.683, 'free':189.450, 'erase':206.533}

def execution_phase(t):
    anchors = (*STRIKES, KEYS['count'], 351*B+START)
    return float(np.interp(t*B+START,anchors,[*range(0,25,2),31.75]))

def analyse(mag):
    # Two orthogonal median filters estimate a harmonic / percussion soft mask.
    # Audio here has 10 Hz bins and 1/60 s hops. Work in blocks to bound RAM.
    m=mag[:,:360].astype('f')
    out=np.empty_like(m)
    for axis,span in [(0,15),(1,11)]:
        pad=[(0,0),(0,0)]
        pad[axis]=(span//2,)*2
        windows=np.lib.stride_tricks.sliding_window_view(np.pad(m,pad,mode='edge'),span,axis)
        for sl in range(0,N,320):
            out[sl:sl+320]=np.median(windows[sl:sl+320],axis=-1)
        if axis==0: tonal=out.copy()
    harmonic=m*tonal**2/(tonal**2+out**2+1e-7)
    noise=m-harmonic
    # Candidate fundamentals, weighted by their second and third partials.
    bins=np.arange(18,114)
    salience=harmonic[:,bins]+.47*harmonic[:,2*bins]+.22*harmonic[:,3*bins]
    pitch=12*np.log2((salience.argmax(1)+18)/44)+69
    delta=np.maximum(np.diff(np.log1p(m[:,18:]),axis=0,prepend=np.log1p(m[:1,18:])),0)
    attack=np.linalg.norm(delta,axis=1)
    local=np.convolve(attack,np.ones(23)/23,'same')
    strength=attack/(.2+local)
    candidates=np.flatnonzero((strength>1.27)&(attack>np.percentile(attack,33)))
    # Suppress repeated triggers within 5 frames of a stronger note.
    blocked=np.zeros(N,bool)
    hits=np.zeros(N)
    for i in candidates[np.argsort(-strength[candidates])]:
        if blocked[i]:continue
        hits[i]=min(1.,.36*strength[i])
        blocked[max(i-5,0):i+6]=True
    def scale(x):
        return np.clip(x/(np.percentile(x,98)+1e-6),0,1)
    drum=scale(np.linalg.norm(noise[:,4:160],axis=1))
    held=scale(np.linalg.norm(harmonic[:,20:120],axis=1))
    notes=np.flatnonzero(hits)
    if not len(notes):raise ValueError('No audible attacks in source')
    line=np.interp(np.arange(N),notes,pitch[np.minimum(notes+2,N-1)])
    line=np.convolve(np.pad(line,4,mode='edge'),np.hanning(9)/4,'valid')
    decay=np.convolve(hits,np.exp(-np.arange(16)/4.6),'full')[:N]
    np.save(NOTES,np.column_stack((hits,line,drum,held,decay)).astype('f'))

@lru_cache(1)
def score():
    return np.load(NOTES)

def play(i):
    S.frame=i
    _,midi,S.drum,S.held,S.note=map(float,score()[i])
    S.melody=np.clip((midi-68)/17,-1.,1.)

def recent(length=50):
    start=max(0,S.frame-length)
    data=score()[start:S.frame+1]
    for j in np.flatnonzero(data[:,0]):
        yield (S.frame-start-j)/length,float(data[j,0]),float(data[j,1])
