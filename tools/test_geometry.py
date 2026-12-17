import unittest
from itertools import product
from geometry import centres, field


class Geometry(unittest.TestCase):
    def test_transitions(self):
        for pair, travel in zip(product((36, 65), repeat=2), (38, 52.5, 52.5, 67)):
            a, b = centres(pair)
            self.assertEqual(b-a, travel)

    def test_rolls(self):
        for widths in product((36, 65), repeat=8):
            xs = list(centres(widths))
            self.assertEqual(xs[-1]+widths[-1]/2, sum(widths)+14)

    def test_field(self):
        self.assertAlmostEqual(field(45), 71.68, delta=0.02)

    def test_invalid(self):
        for widths, gap in [([35], 2), ([36], -1)]:
            with self.assertRaises(ValueError):
                list(centres(widths, gap))
