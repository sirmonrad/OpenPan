import unittest
from meter import Meter, sample


class Bus:
    def __init__(self, status):
        self.status = status

    def readfrom_mem(self, address, register, length):
        assert (address, register, length) == (0x36, 0x0B, 3)
        return bytes((self.status, 0xfa, 0xbc))


class Travel(unittest.TestCase):
    def test_sensor(self):
        self.assertEqual(sample(Bus(32)), 0xabc)
        for status in (0, 40, 48):
            with self.assertRaises(ValueError):
                sample(Bus(status))

    def test_wrap_both_directions(self):
        for direction in (1, -1):
            m = Meter(4000, direction)
            for i in range(1, 65):
                travel = m.update((4000+direction*i*128) % 4096, 5)
            self.assertEqual(travel, 67)
            with self.assertRaises(ValueError):
                m.update((4000+direction*128) % 4096, 5)

    def test_faults(self):
        for angle, elapsed in ((1025, 5), (1, 41), (3900, 5)):
            with self.assertRaises(ValueError):
                Meter(0).update(angle, elapsed)
