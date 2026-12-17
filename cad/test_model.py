"""Run from root with python -m unittest discover -s cad."""
import unittest
from math import sqrt, pi
from model import Design, axle, build, check


class Fit(unittest.TestCase):
    def test_sweep(self):
        p = Design()
        model = build(p)
        # Enclose all rotations of the coaxial drive, flanges and knob.
        # Extra radial stock on each envelope checks running clearance.
        x = p.spool_x
        envelopes = [
            axle(x, 13, 12.7, 39.4),
            axle(x, 13, 7.1, 50.7),
            axle(x, 13, 3.55, p.height + 10),
            axle(x, 13, 11.1, 7.2, p.height/2 + 4),
        ]
        for key in ("take_up", "wind_knob", "drive"):
            model.pop(key)
        for name, stationary in model.items():
            for e in envelopes:
                self.assertLess(stationary.intersect(e.val()).Volume(), 1e-5, name)
        radius = sqrt(7**2 + 1650*p.film/pi)
        self.assertLess(radius, 12.5)

    def test_alternate(self):
        p = Design(film=.16, aperture=36, bore=48, width=172)
        check(build(p), p)

    def test_collision(self):
        p = Design(spool_x=53)
        with self.assertRaisesRegex(ValueError, "Interference"):
            check(build(p), p)
