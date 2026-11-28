"""Tests des premières expériences"""
import importlib.util
from pathlib import Path
import unittest
import numpy as np


EXPERIENCES = Path(__file__).resolve().parent.parent / "experiences"


def charger(nom):
    spec = importlib.util.spec_from_file_location(nom, EXPERIENCES / (nom + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


variance = charger("02_variance_dimension_1")
covariance = charger("03_covariance_dimension_2")


class TestExperiences(unittest.TestCase):
    def test_variance_constante(self):
        self.assertEqual(variance.variance_blocs(np.ones(20), 5), 0)

    def test_covariance_symetrique_et_positive(self):
        x = covariance.simuler(np.random.default_rng(10), "Student t5", n=30)
        s = covariance.covariance_tronquee(x)
        np.testing.assert_allclose(s, s.T)
        self.assertTrue(np.min(np.linalg.eigvalsh(s)) >= -1e-10)

    def test_poids_portefeuille(self):
        w = covariance.poids_min_variance(covariance.SIGMA)
        self.assertAlmostEqual(w.sum(), 1)
        self.assertTrue(np.all(w >= 0))

    def test_cible_simulee(self):
        rng = np.random.default_rng(12)
        x = covariance.simuler(rng, "Normale", n=30000)
        np.testing.assert_allclose(np.cov(x, rowvar=False), covariance.SIGMA, atol=0.06)


if __name__ == "__main__":
    unittest.main()
