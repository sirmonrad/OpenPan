import unittest
from math import inf, radians, tan
from optics import BASE, targets


class Optics(unittest.TestCase):
    def test_infinity(self):
        self.assertEqual(targets(inf), (0, 0, 0, 58.5, 32.4, 21.6, 0))

    def test_reflection(self):
        for d in (800, 1000, 2000, 5000):
            ext, angle, travel, wide, normal, height, shift = targets(d)
            self.assertAlmostEqual(d*tan(2*radians(angle)), BASE)
            self.assertAlmostEqual(1/(50+ext) + 1/d, 1/50)
            self.assertAlmostEqual(wide/height, 65/24)
            self.assertLess(shift, 0)

    def test_domain(self):
        with self.assertRaises(ValueError):
            targets(50)
