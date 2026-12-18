import unittest
from qualify import donor, transport


class Qualification(unittest.TestCase):
    def test_register(self):
        rows = [dict(sample_id="a", lens_version="example", datum="seat",
                     register_mm=v, sweep_clearance_mm=".2", uncertainty_mm=".01")
                for v in ("50", "50.01", "50.03")]
        self.assertIn("0.03", donor(rows))
        for field, value in (("datum", ""), ("register_mm", "50.031"),
                             ("sweep_clearance_mm", ".01"), ("register_mm", "NaN")):
            with self.assertRaises(ValueError):
                donor(rows[:2]+[{**rows[2], field:value}])

    def test_pitch(self):
        rows = [dict(mechanism="sprocket", stock=s, fill=f, index=i, pitch_mm="66.5", clean="yes")
                for s in "abc" for f in ("low", "mid", "high") for i in range(1,11)]
        self.assertIn("90 pitches", transport(rows))
        for field, value in (("index", 2), ("pitch_mm", "66.49"), ("pitch_mm", "67.5"),
                             ("clean", "no"), ("mechanism", "roller")):
            with self.assertRaises(ValueError):
                transport([{**rows[0], field:value}]+rows[1:])

    def test_empty(self):
        for check in (transport, donor):
            with self.assertRaises(ValueError):
                check([])
