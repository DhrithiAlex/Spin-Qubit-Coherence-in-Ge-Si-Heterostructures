import unittest
import numpy as np
from gesi_spin_qubit.simulator import GeSiSpinQubitSimulator
class TestSpin(unittest.TestCase):
    def test_rabi(self):
        s=GeSiSpinQubitSimulator();w=2*np.pi*1e8
        j=s.simulate_rabi(Omega_R=w,T2_star=np.inf,duration=20e-9,n_points=100)
        np.testing.assert_allclose(j["p_up"],(1+np.cos(w*j["time"]))/2,atol=1e-12)
    def test_ramsey(self):
        s=GeSiSpinQubitSimulator()
        j=s.simulate_ramsey(T2_star=84e-9,duration=84e-9,n_points=100)
        self.assertAlmostEqual(j["contrast"][-1],np.exp(-1),places=12)
        j=s.simulate_ramsey(T2_star=84e-9,duration=100e-9,n_points=100,detuning=1e7)
        np.testing.assert_allclose(j["contrast"],np.exp(-j["time"]/84e-9)*np.cos(1e7*j["time"]),atol=1e-12)
    def test_relaxation(self):
        s=GeSiSpinQubitSimulator(gamma_relax=2e6)
        j=s.simulate_ramsey(T2_star=np.inf,duration=1e-6,n_points=100)
        self.assertAlmostEqual(j["contrast"][-1],np.exp(-1),places=12)
