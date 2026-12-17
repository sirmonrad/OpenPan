from itertools import product
import unittest
from formats import Roll, pitch, width, OUTER
from unittest.mock import patch


class Formats(unittest.TestCase):
    def test_contacts(self):
        results = [width(c) for c in product((False, True), repeat=4)]
        self.assertEqual(results.count(None), 14)
        self.assertEqual(width((1,0,1,0)), 36)
        self.assertEqual(width((0,1,0,1)), 65)

    def test_sequences(self):
        for sequence in product((36,65), repeat=8):
            roll = Roll()
            pos = 0
            for i, w in enumerate(sequence):
                roll.update(None, pos, True)
                roll.update(w, pos, True)
                if i:
                    self.assertEqual(roll.state, "WIND")
                    pos += roll.target
                    roll.update(w, pos, True)
                self.assertEqual(roll.state, "READY")
                roll.update(w, pos, True)
            self.assertEqual(roll.frames, 8)
            self.assertEqual(pos+(sequence[0]+sequence[-1])/2, sum(sequence)+14)

    def wind(self):
        roll = Roll()
        for w in (65,65,36):
            roll.update(w, 0, True)
        return roll

    def test_measured_edges(self):
        with patch.dict(OUTER, {36: 38.2}):
            self.assertAlmostEqual(pitch(36,36), 40.2)
            self.assertAlmostEqual(pitch(36,65), 53.6)
            self.assertEqual(pitch(65,65), 67)
            r = self.wind()
            self.assertAlmostEqual(r.target, 53.6)
        with patch.dict(OUTER, {36: 35}):
            with self.assertRaises(ValueError):
                pitch(36,36)

    def test_travel(self):
        self.assertEqual([pitch(a,b) for a,b in product((36,65), repeat=2)],
                         [38,52.5,52.5,67])
        r = self.wind()
        r.update(36, 51.99, True)
        self.assertEqual(r.state, "WIND")
        self.assertTrue(r.in_window(52))
        self.assertTrue(r.in_window(53))
        r.update(36, 52.5, True)
        self.assertEqual(r.state, "READY")

    def test_fault_latches(self):
        for mask, pos in ((None,0),(65,0),(36,53.01),(36,-.51)):
            r = self.wind()
            with self.assertRaises(ValueError):
                r.update(mask, pos)
            with self.assertRaises(ValueError):
                r.update(36, 52.5, True)
        r = Roll()
        with self.assertRaises(ValueError):
            r.update(65, .2, True)
