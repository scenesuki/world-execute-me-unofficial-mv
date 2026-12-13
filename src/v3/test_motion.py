"""Geometry, seek, attack timing and cache isolation tests for the V3 score."""
import unittest
from make import surface
from film import render,cut,cuts,ROOT,N,B,START,FPS,features
from journey import wave,bead
from audio import DATA
import numpy as np
class Motion(unittest.TestCase):
    def test_unroll(self):
        for t in np.linspace(71.86,78.75,15):
            x,y=wave(t,np.linspace(-1,1,2001))
            length=np.hypot(np.diff(x),np.diff(y)).sum()
            self.assertAlmostEqual(length,2*np.pi*276,delta=.005)
    def test_material_point(self):
        # No jump as the straightened circle picks up the first oscillation.
        a=np.arange(cut(79)-14,cut(79)+14)/FPS
        xy=np.array([wave(t,bead(t)) for t in (a-START)/B])
        self.assertLess(np.linalg.norm(np.diff(xy,axis=0),axis=1).max(),24)
    def test_clock(self):
        self.assertEqual(features().shape,(N,8))
        self.assertTrue(np.isfinite(features()).all())
        self.assertEqual(cuts[-1],12741)
        self.assertTrue(DATA.is_relative_to(ROOT/'work/v3'))
        # Strong musical attacks measured in music.flac, before drawing.
        for beat,onset in [(32,14.985),(79,36.667),(103,47.75),(128,59.30),(239,110.533),
                           (255,117.917),(319.25,147.567),(343.25,158.65),(352,162.69),
                           (410,189.45),(445,205.617),(447,206.533)]:
            frame=cut(beat)
            self.assertLessEqual(abs(frame-round(onset*FPS)),2)
            self.assertLessEqual(abs(np.argmax(features()[frame-5:frame+6,6])-5),2)
    def test_score(self):
        from score import score, STRIKES, execution_phase
        data=score()
        self.assertEqual(data.shape,(N,5))
        self.assertTrue(np.isfinite(data).all())
        self.assertGreater(np.count_nonzero(data[:,0]),100)
        for i,sec in enumerate(STRIKES):
            self.assertAlmostEqual(execution_phase((sec-START)/B),i*2)
            self.assertLessEqual(abs(round(sec*FPS)-cut(319.25+2*i)),2)
    def test_depth(self):
        from spatial import Lens
        lens=Lens((0,0,-1200),focus=1200)
        pts=lens.camera([(200,0,0),(200,0,-600),(1,0,-1300),(30,2,0)])
        self.assertTrue(np.allclose(lens.screen(pts)[:2],[(200,0),(400,0)]))
        parts=list(lens.clip(pts))
        self.assertEqual(len(parts),2)
        self.assertTrue(all(np.min(p[:,2])>=lens.near-1e-6 for p in parts))
    def test_random_seek(self):
        px,s=surface(320)
        probes=cuts[1:-1]+[cut(b) for b in (79,103,126,191.2,222.5,343.25,380.5,418.8)]
        def draw(i):
            render(s,i)
            return px.tobytes()
        truth={i:draw(i) for i in probes}
        for i in reversed(probes):self.assertEqual(draw(i),truth[i],i)
    def test_seams(self):
        pix,s=surface(320)
        for i in cuts[1:-1]:
            render(s,i-1)
            a=pix[:,:,:3].astype('f')
            render(s,i)
            self.assertLess(np.mean(abs(a-pix[:,:,:3])),30,i)
if __name__=='__main__':unittest.main()
