"""Geometry, seek, attack timing and cache isolation tests for the V4 score."""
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
        self.assertTrue(DATA.is_relative_to(ROOT/'work/v4'))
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
    def test_profile_turn(self):
        from interlude import face_mesh
        # Compare the profiles in the same direction. The nose is the
        # frontmost landmark between brow and lip, not a fixed mesh row.
        jaws=[]
        for phase,direction in [(0,1),(1,-1)]:
            x,y,_=face_mesh(0,phase,301)
            front=direction*x[:,0]
            self.assertGreater(front.max(),260)
            tip=y[front.argmax(),0]
            self.assertTrue(-5<tip<30)
            bridge=np.interp(-75,y[:,0],front)
            self.assertTrue(35<front.max()-bridge<65)
            jaws.append(np.interp(155,y[:,0],np.ptp(x,axis=1)))
        self.assertGreater(jaws[1],1.6*jaws[0])
        for phase in np.linspace(0,1,19):
            for coord in face_mesh(6,phase):
                self.assertTrue(np.isfinite(coord).all())
                np.testing.assert_allclose(coord[:,0],coord[:,-1],atol=1e-7)

    def test_aubergine(self):
        from life import aubergine
        t=np.linspace(0,1,101)
        x,y,angle,r=aubergine(np.arccos(1-2*t))
        self.assertTrue(np.isfinite(r).all())
        np.testing.assert_allclose(r[[0,-1]],0,atol=1e-5)
        self.assertTrue((np.diff(y)>0).all())
        self.assertGreater(angle[-1]-angle[0],.5)
        self.assertGreater(x[0]-x[-1],.4*np.ptp(y))
        self.assertGreater(r[75],1.7*r[20])
        self.assertLess(r.max(),.28*np.ptp(y))

    def test_role_reversal(self):
        from interlude import tether
        for t in (1,2.3,7.1,7.8):
            u,left,right=tether(t)
            self.assertEqual(u,float(t>5))
            lead=(left[1]+198 if not u else 198-right[1])/79
            self.assertAlmostEqual(lead,np.sin(t*2.02))

    def test_rewrite_seams(self):
        # Retreating letters and the transition to daytime end inside a reel.
        px,s=surface(320)
        for i in (cut(193.32),cut(199),cut(199.81),cut(207),cut(215.8)):
            render(s,i-2)
            for j in range(i-1,i+3):
                prev=px[:,:,:3].astype('f')
                render(s,j)
                self.assertLess(abs(prev-px[:,:,:3]).mean(),26,j)

    def test_clock_aperture(self):
        # After the two flowers reach full size, the transition must already
        # contain every visible line of the unmasked orbit, even at its edges.
        from drawing import tr,bg,K
        from journey import binary
        px,s=surface(480)
        for i in range(cut(119.76)+1,cut(120.42)+2):
            render(s,i,texture=False)
            actual=px.copy()
            with tr(240,135,0,.25):
                bg(K)
                binary((i/FPS-START)/B)
            np.testing.assert_array_equal(actual,px,err_msg=str(i))

    def test_pulse_lock(self):
        from interlude import pulse_pair,PULSE_CENTER
        from score import play
        features()
        # On the parallel rails both balls have identical displacement.
        # In the ring they have identical height and radius at every frame.
        for start,end,ring in [(227,230,False),(234.32,237.45,True)]:
            heights=[];sizes=[]
            for i in range(cut(start)+1,cut(end)):
                play(i)
                (_,x0,y0,s0),(_,x1,y1,s1)=pulse_pair((i/FPS-START)/B)
                self.assertAlmostEqual(s0,s1)
                k=PULSE_CENTER
                if ring:
                    np.testing.assert_allclose(y0,y1,atol=1e-10)
                    np.testing.assert_allclose(x0,-x1,atol=1e-10)
                    self.assertGreater(x1[0,k],270)
                else:
                    np.testing.assert_allclose(y1-y0,206,atol=1e-10)
                    np.testing.assert_allclose(x0,x1,atol=1e-10)
                    self.assertAlmostEqual(x0[0,k],0)
                heights.append(y0[0,k])
                sizes.append(s0)
            self.assertGreater(np.ptp(heights),100)
            self.assertGreater(np.ptp(sizes),10)
        for z,x,y,size in pulse_pair(237.46):
            np.testing.assert_allclose([x[0,k],y[0,k],size],[z*304,0,32],atol=1e-10)

    def test_echoes_and_loss(self):
        from interlude import ECHOES
        from execution import REMAINS
        self.assertEqual(len(ECHOES),6)
        self.assertTrue(np.all(np.diff(ECHOES)>0))
        self.assertEqual(REMAINS,'E E U I N')

    def test_solution(self):
        from ending import escape_offset,locus
        x,y=locus(np.linspace(0,2*np.pi,1025),1)
        np.testing.assert_allclose((x*x+y*y-1)**3,-x*x*y**3,atol=1e-10)
        self.assertGreater(escape_offset(412.22),escape_offset(414.99))
        self.assertGreater(escape_offset(414.99),0)
        for t in [410,412.72,415.43]:
            self.assertEqual(escape_offset(t),0)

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
        probes=cuts[1:-1]+[cut(b) for b in (79,103,120.38,126,161,174.8,179,191.2,196.9,213,222.5,228,235.4,259,343.25,375,380.5,412.3,418.8)]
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
