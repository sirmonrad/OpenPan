from unittest import TestCase
from profile_check import minimum_height


class Envelope(TestCase):
    def test_two_positions(self):
        rows = [dict(sample_id="dummy",focus=f,z_start_mm=54,z_end_mm=124,
                     radius_mm=46,allowance_mm=0) for f in ("near","infinity")]
        self.assertAlmostEqual(minimum_height(rows,50),78.376)
        rows[0]["allowance_mm"] = 1
        self.assertAlmostEqual(minimum_height(rows,50),79.376)
        for incomplete in ([],rows[:1],rows+rows,[rows[0],dict(rows[1],radius_mm="nan")]):
            with self.assertRaises(ValueError):
                minimum_height(incomplete,50)
