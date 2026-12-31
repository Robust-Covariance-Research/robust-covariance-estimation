from importlib import import_module
import unittest

import numpy as np

exp = import_module("experiences.07_sensibilite_troncature")


class TestTroncature(unittest.TestCase):
    def test_covariance_cible(self):
        for rho in exp.CORRELATIONS:
            s = exp.cible(rho)
            self.assertAlmostEqual(s[0, 1] / np.sqrt(s[0, 0] * s[1, 1]), rho)
            self.assertGreater(np.linalg.eigvalsh(s).min(), 0)
        with self.assertRaises(ValueError):
            exp.cible(1)

    def test_matrices_et_poids(self):
        for loi in exp.LOIS:
            x = exp.simuler(np.random.default_rng(42), loi, 30, exp.cible(.3))
            for s in exp.estimateurs(x).values():
                np.testing.assert_allclose(s, s.T)
                self.assertGreaterEqual(np.linalg.eigvalsh(s).min(), -1e-10)
                w = exp.base.poids_min_variance(s)
                self.assertAlmostEqual(w.sum(), 1)
                self.assertTrue(np.all(w >= 0))

    def test_borne_risque(self):
        sigma = exp.cible(.8)
        m = exp.mesures(np.diag([1., 2.]), sigma)
        self.assertLessEqual(m["erreur_risque"], m["borne_risque"] + 1e-12)
        self.assertGreaterEqual(m["surcroit"], -1e-12)
        oracle = exp.mesures(sigma, sigma)
        self.assertAlmostEqual(oracle["surcroit"], 0)
        self.assertAlmostEqual(oracle["spectrale_rel"], 0)

    def test_troncature_limite(self):
        x = exp.simuler(np.random.default_rng(4), "Normale", 30, exp.cible(.3))
        np.testing.assert_allclose(exp.base.covariance_tronquee(x, 1e9),
                                   np.cov(x, rowvar=False))

    def test_reproductibilite(self):
        a = exp.experience("Student t3", .3, n=20, repetitions=3)
        b = exp.experience("Student t3", .3, n=20, repetitions=3)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 7)
        with self.assertRaises(ValueError):
            exp.experience("Normale", .3, seuils=(0,))
