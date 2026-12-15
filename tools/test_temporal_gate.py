import unittest
import numpy as np
from temporal_gate import measure

class Tests(unittest.TestCase):
    def setUp(self):
        self.a=np.repeat(np.arange(1024,dtype=np.float32).reshape(1,32,32)%60+80,12,axis=0)
        self.m=np.ones((32,32),bool)
    def test_static(self):
        r=measure(self.a,self.m);self.assertEqual(r['global_curvature_p95'],0);self.assertEqual(r['local_curvature_p95'],0)
    def test_linear_fade(self):
        r=measure(self.a+np.arange(12)[:,None,None]*2,self.m);self.assertEqual(r['global_curvature_p95'],0)
    def test_global_flicker(self):
        r=measure(self.a+((np.arange(12)%2)*12)[:,None,None],self.m);self.assertEqual(r['global_curvature_p95'],12);self.assertEqual(r['local_curvature_p95'],0)
    def test_local_noise(self):
        r=measure(self.a+np.random.default_rng(42).normal(0,5,self.a.shape),self.m);self.assertGreater(r['local_curvature_p95'],7);self.assertLess(r['global_curvature_p95'],1)
    def test_mask(self):
        a=self.a.copy();a[::2,:16]+=30;self.m[:16]=False;self.assertEqual(measure(a,self.m)['global_curvature_p95'],0)
    def test_invalid(self):
        with self.assertRaises(ValueError):measure(self.a[:3],self.m)
if __name__=='__main__':unittest.main()
