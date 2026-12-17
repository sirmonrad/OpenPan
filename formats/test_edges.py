import unittest
from edges import projection, tip


class Shadow(unittest.TestCase):
    def test_recut(self):
        for d in (40,50,60,70):
            width, blur, lit, outer = projection(d, 8, tip(d))
            self.assertAlmostEqual(width, 36)
            self.assertAlmostEqual(outer-lit, 2*blur)

    def test_sensitivity(self):
        self.assertGreater(projection(40,8)[0], 36)
        self.assertLess(projection(60,8)[0], 36)
        self.assertAlmostEqual(projection(50,8)[1], .884, places=3)
