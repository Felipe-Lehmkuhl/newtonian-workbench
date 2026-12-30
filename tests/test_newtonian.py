import math
import unittest
from newtonian import Newtonian,balance_position,drift_seconds
class OpticsTests(unittest.TestCase):
    def setUp(self): self.n=Newtonian()
    def test_ratio(self): self.assertAlmostEqual(self.n.focal_ratio,900/114)
    def test_eyepiece(self):
        o=self.n.eyepiece(10,50)
        self.assertEqual(o["magnification"],90)
        self.assertAlmostEqual(o["exit_pupil_mm"],114/90)
        self.assertAlmostEqual(o["true_fov_deg"],50/90)
    def test_field_stop(self):
        self.assertAlmostEqual(self.n.eyepiece(25,50,27)["true_fov_deg"],math.degrees(2*math.atan(27/1800)))
    def test_rayleigh(self): self.assertAlmostEqual(self.n.rayleigh_arcsec(),1.21405,places=4)
    def test_mask_area(self): self.assertAlmostEqual(self.n.masked(80).clear_area_mm2/self.n.clear_area_mm2,(80/114)**2)
    def test_obstruction_mask(self):
        n=Newtonian(114,900,25); m=n.masked(80)
        self.assertAlmostEqual(m.clear_area_mm2/n.clear_area_mm2,(80**2-25**2)/(114**2-25**2))
        self.assertGreater(m.rayleigh_arcsec(),n.rayleigh_arcsec())
    def test_secondary(self):
        self.assertAlmostEqual(self.n.secondary_minor_axis(180),22.8)
        self.assertAlmostEqual(self.n.secondary_minor_axis(180,10),30.8)
    def test_drift(self):
        self.assertAlmostEqual(drift_seconds(1),86164.0905/360)
        self.assertAlmostEqual(drift_seconds(1,60),2*drift_seconds(1))
    def test_balance(self): self.assertAlmostEqual(balance_position([1000,200],[0,300]),50)
    def test_invalid(self):
        for f in [lambda:Newtonian(0),lambda:Newtonian(114,900,114),lambda:self.n.masked(120),lambda:self.n.eyepiece(float("nan")),lambda:self.n.secondary_minor_axis(900),lambda:drift_seconds(1,90),lambda:balance_position([1],[1,2])]:
            with self.assertRaises(ValueError): f()
if __name__=="__main__": unittest.main()
