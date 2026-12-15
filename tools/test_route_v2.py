import unittest
from route_v2 import plan

class Routes(unittest.TestCase):
    def p(self, task, avail, **kwargs):
        return plan(task,avail,inputs_authorized=True,parent_locked=True,**kwargs)
    def test_missing_permission(self):
        self.assertEqual(plan('culture',{'webgpu':True},parent_locked=True)['state'],'blocked')
    def test_missing_lock(self):
        self.assertEqual(plan('culture',{'webgpu':True},inputs_authorized=True)['state'],'blocked')
    def test_primary(self):
        self.assertEqual(self.p('culture',{'webgpu':True})['route'],'webgpu')
    def test_no_silent_fallback(self):
        self.assertEqual(self.p('culture',{'egl_glsl':True})['state'],'blocked')
    def test_fallback(self):
        r=self.p('culture',{'egl_glsl':True},allow_fallback=True); self.assertTrue(r['fallback']); self.assertFalse(r['production_approved'])
    def test_no_2d_substitution(self):
        self.assertEqual(self.p('building_3d',{'pixel_gate':True},allow_fallback=True)['state'],'blocked')
    def test_reconstruction(self):
        self.assertEqual(self.p('reconstruction',{'photo_mesh':True},allow_fallback=True)['route'],'photo_mesh')
    def test_parametric(self):
        self.assertEqual(self.p('parametric',{'geometry_nodes':True})['state'],'prototype_only')
    def test_raster(self):
        self.assertEqual(self.p('building_raster',{'pixel_gate':True})['evidence_level'],'synthetic_test')
    def test_unknown(self):
        with self.assertRaises(ValueError): self.p('unknown',{})
    def test_nonboolean(self):
        with self.assertRaises(ValueError): self.p('culture',{'webgpu':'yes'})
    def test_empty(self):
        self.assertEqual(self.p('culture',{},allow_fallback=True)['state'],'blocked')

if __name__=='__main__': unittest.main()
