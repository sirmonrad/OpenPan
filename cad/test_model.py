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
            axle(x, 13, 3.55, p.height + 4, 4),
            axle(x, 13, 11.1, 7, p.height/2 + 4),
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

    def test_stack_and_pitch(self):
        p = Design(donor_stack=7.2, shim=.3)
        parts = build(p)
        seat = parts["press_adapter"].BoundingBox().zmax
        self.assertAlmostEqual(seat + p.donor_stack + p.shim, p.register)
        self.assertAlmostEqual(parts["wind_guide"].BoundingBox().xlen * 2*pi, p.advance)
        with self.assertRaises(ValueError):
            build(Design(donor_stack=30))

    def test_calibration(self):
        from calibrate import corrections
        self.assertAlmostEqual(corrections(670, 20)["clear gap for 65 mm gate (mm)"], 2)
        self.assertGreater(corrections(665, 20)["index correction per frame (degrees)"], 0)
        with self.assertRaises(ValueError):
            corrections(1, 0)

    def test_fork_and_dial_sweep(self):
        p = Design()
        model = build(p)
        top = p.height/2
        x = -p.spool_x
        r = p.advance/(4*pi)
        for key in ("rewind", "index", "wind_pin"):
            model.pop(key)
        for sweep in (axle(x, 13, 3.1, top-19, (top+21)/2),
                      axle(x, 13, 10.1, 6, top+3.5),
                      axle(p.roller_x, r, 6.6, 4, top+2.5)):
            for name, stationary in model.items():
                self.assertLess(stationary.intersect(sweep.val()).Volume(), 1e-5, name)
