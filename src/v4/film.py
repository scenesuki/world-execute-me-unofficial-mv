"""V4. Reels split the encoding work only. Geometry uses one continuous clock."""
from drawing import *
from audio import DATA,prep_audio
from camera import link
from score import play,NOTES
from journey import maths,electric,orbits
def direct(t):
    if t<61.25:
        from opening import launch
        return launch(t)
    if t<63.0:
        from opening import launch
        return link(t,61.25,63.0,launch,maths,'lens',edge=R)
    if t<103:return maths(t)
    if t<126:return electric(t)
    if t<157:return orbits(t)
    from life import life
    if t<159:return link(t,157,159,orbits,life,'fold',edge=K)
    if t<191:return life(t)
    from interlude import interlude
    if t<255:return interlude(t)
    from rupture import rupture
    if t<383:return rupture(t)
    from ending import finale
    return finale(t)
@lru_cache(1)
def features():
    if not (DATA.is_file() and NOTES.is_file()):
        prep_audio()
    return np.load(DATA)
def render(surface,i,texture=True):
    S.canvas=surface.getCanvas()
    t=(i/FPS-START)/B
    S.hit,_,S.voice,_,S.hi,_,S.transient,S.tone=map(float,features()[i])
    play(i)
    S.pulse=.23*exp(-5*(t%1))+.27*S.note+.23*S.drum+.13*S.transient+.14*S.hit
    C.save()
    w,h=surface.width(),surface.height()
    C.scale(w/1920,h/1080);C.translate(960,540)
    bg()
    # Three time samples during fast, legible strokes and the fracture burst.
    # Short shutter, centred on the displayed frame, with no sampling across clips.
    smear=any(a<t<z for a,z in ((196.19,197.35),(212.14,213.67),
                (323.3,325.05),(329.33,331.26),
                (335.4,337.05),(343.31,349.35)))
    if smear:
        for offset,alpha in [(-.31,255),(.31,128),(0,128)]:
            C.saveLayerAlpha(None,alpha)
            with tr():direct(t+offset/(B*FPS))
            C.restore()
    else:
        with tr():direct(t)
    C.restore()
    if texture:C.drawImage(stock(w,h),0,0)
