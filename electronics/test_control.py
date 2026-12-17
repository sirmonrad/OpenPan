import unittest
from exposure import recommend
from drive import Ramp, trial


class Control(unittest.TestCase):
    def test_reference(self):
        lux, speed, error = recommend(24000, 100, 8)
        self.assertEqual((lux, speed, error), (20000, 125, 0))
        self.assertEqual(recommend(24000, 200, 8, 1)[1], 125)

    def test_range(self):
        for raw in (0, 65535):
            with self.assertRaises(ValueError):
                recommend(raw, 100, 8)
        self.assertLess(recommend(1, 100, 8)[2], -1)

    def test_interlocks(self):
        with self.assertRaises(ValueError):
            trial()
        for flags in ((0,1,1), (1,0,1), (1,1,0)):
            with self.assertRaises(ValueError):
                Ramp().duty(0, 5, *flags)

    def test_ramp(self):
        r = Ramp()
        self.assertEqual([r.duty(x, 5, 1, 1, 1) for x in (0,60,66.5)], [35,18,0])
        with self.assertRaises(ValueError):
            Ramp().duty(0, 301, 1, 1, 1)
        with self.assertRaises(ValueError):
            Ramp().duty(30, 8001, 1, 1, 1)
