from unittest import TestCase
from gate import gate, HOLES, box


class Gate(TestCase):
    def test_aperture(self):
        parts=gate()
        for name,part in parts.items():
            self.assertTrue(part.isValid())
            self.assertAlmostEqual(part.BoundingBox().zlen,1.5)
            self.assertLess(part.intersect(box(65,24,6).val()).Volume(),1e-5)
        self.assertAlmostEqual(parts["rail"].BoundingBox().zmin,0)
        self.assertAlmostEqual(parts["spacer"].BoundingBox().zmin,1.5)

    def test_fastener_margin(self):
        for x,y in HOLES:
            self.assertGreaterEqual(abs(y)-2.25-17.5,1)
            self.assertGreaterEqual(47/2-abs(y)-2.25,.5)
