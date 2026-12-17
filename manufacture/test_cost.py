from decimal import Decimal as D
from unittest import TestCase
from cost import calculate, plans


class Pricing(TestCase):
    def setUp(self):
        self.rows=list(plans())
        self.prices={row[0]:row[3] for row in self.rows}
        self.prices['extras']=D(0)

    def test_baseline(self):
        self.assertEqual(calculate(self.rows,self.prices), (D("283.30"), [], "BELOW"))
        self.assertEqual(sum(r[4] for r in self.rows), D("767.90"))

    def test_strict_limit(self):
        self.prices["extras"]=D("216.70")
        self.assertEqual(calculate(self.rows,self.prices)[2],"AT OR ABOVE")

    def test_unknown(self):
        self.prices["B05"]=None
        self.assertEqual(calculate(self.rows,self.prices)[1:],(["B05"],"INCOMPLETE"))

    def test_invalid(self):
        for v in ("-1","NaN","Infinity"):
            self.prices["extras"]=D(v)
            with self.assertRaises(ValueError):
                calculate(self.rows,self.prices)
        self.prices.pop("extras")
        with self.assertRaises(ValueError):
            calculate(self.rows,self.prices)
