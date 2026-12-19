import unittest
from handheld import EYE_X, EYE_Z, FRAME_Z, RADIUS, START, END, clearance, frame, sight, cq


def cone(y, focal):
    # Independently loft the intended rectangle from just ahead of the eye.
    w, h = frame(focal)
    sections = []
    for z in (EYE_Z+1, END):
        scale = (z-EYE_Z)/(FRAME_Z-EYE_Z)
        profile = cq.Workplane("XY", origin=(EYE_X, y, z))
        sections.append(profile.rect(w*scale, h*scale).val())
    return cq.Solid.makeLoft(sections, ruled=True)


class Handheld(unittest.TestCase):
    def test_sight_and_barrel(self):
        barrel = cq.Workplane("XY", origin=(0,0,START)).circle(RADIUS).extrude(END-START).val()
        for lift in (0,30):
            for focal in (45,47,50):
                with self.subTest(lift=lift, focal=focal):
                    field = cone(54+lift, focal)
                    hood = sight(lift, focal)
                    self.assertLess(field.intersect(hood).Volume(), 1e-5)
                    self.assertEqual(field.intersect(barrel).Volume() > 1e-5, lift == 0)
                    self.assertEqual(clearance(54+lift, focal) > 0, lift == 30)

    def test_framing(self):
        self.assertAlmostEqual(frame(50)[0],44.46)
        self.assertAlmostEqual(frame(50)[1],16.416)
        self.assertAlmostEqual(clearance(84, 50), 5.624)
