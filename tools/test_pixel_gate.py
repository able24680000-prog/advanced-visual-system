import unittest
import numpy as np
from pixel_gate import compare


class GateTests(unittest.TestCase):
    def setUp(self):
        self.src = np.zeros((10, 10, 3), dtype=np.uint8)
        self.allow = np.zeros((10, 10), dtype=bool)
        self.allow[2:8, 2:8] = True
        self.protect = np.zeros_like(self.allow)
        self.protect[2:8, 4] = True
        self.dst = self.src.copy()
        self.dst[3, 3] = 1

    def check(self):
        return compare(self.src, self.dst, self.allow, self.protect)

    def test_legal_change(self):
        self.assertTrue(self.check()['pass'])
        self.assertEqual(self.check()['editable_changed'], 1)

    def test_outside_one_pixel(self):
        self.dst[0, 0, 0] = 1
        self.assertFalse(self.check()['pass'])
        self.assertEqual(self.check()['outside_changed'], 1)

    def test_protected_one_pixel(self):
        self.dst[3, 4, 0] = 1
        self.assertFalse(self.check()['pass'])
        self.assertEqual(self.check()['protected_changed'], 1)

    def test_shape_mismatch(self):
        with self.assertRaises(ValueError):
            compare(self.src, self.dst[:-1], self.allow, self.protect)

    def test_empty_editable(self):
        with self.assertRaises(ValueError):
            compare(self.src, self.dst, self.allow, self.allow)

    def test_no_change_not_visual_approval(self):
        result = compare(self.src, self.src, self.allow, self.protect)
        self.assertTrue(result['pass'])
        self.assertEqual(result['editable_changed'], 0)


if __name__ == '__main__':
    unittest.main()
