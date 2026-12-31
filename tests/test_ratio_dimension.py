from importlib import import_module
import unittest

import numpy as np

ratio = import_module("experiences.09_ratio_dimension")
base = import_module("experiences.03_covariance_dimension_2")


class TestRatio(unittest.TestCase):
    def test_equivalence_par_paires(self):
        rng = np.random.default_rng(42)
        for n, d in ((5, 10), (40, 4), (2, 2)):
            x = rng.normal(size=(n, d))
            np.testing.assert_allclose(ratio.tronquee(x), base.covariance_tronquee(x, 1),
                                       atol=1e-12)
        np.testing.assert_array_equal(ratio.tronquee(np.ones((4, 2))), np.zeros((2, 2)))

    def test_cycle_sur_cinq_observations(self):
        rng = np.random.default_rng([2028, 10, 0])
        s = ratio.multi.cible(10, .05)
        x = rng.standard_normal((53, 100, 10))[-1, :5] @ np.linalg.cholesky(s).T
        for matrice in (np.cov(x.T), ratio.tronquee(x)):
            w = ratio.multi.poids(matrice)
            self.assertAlmostEqual(w.sum(), 1)
            self.assertGreaterEqual(w.min(), -1e-12)
            self.assertLess(w @ matrice @ w - (matrice @ w).min(), 1e-8)

    def test_grille_et_temoins(self):
        lignes = [dict(zip(ratio.COLONNES, r)) for r in ratio.experience(10, "t3", 3)]
        self.assertEqual(len(lignes), 30)
        for r in lignes:
            self.assertEqual(r["ratio"], r["d"]/r["n"])
            self.assertLessEqual(r["ic95_bas"], r["ecart_empirique"])
            self.assertLessEqual(r["ecart_empirique"], r["ic95_haut"])
            if r["methode"] == "T1_trace_oracle":
                self.assertAlmostEqual(r["ecart_t1"], 0)
            if r["methode"] == "Equipondere":
                self.assertIsNone(r["biais_risque"])
        self.assertEqual(ratio.intervalle([1., 1., 1.]), (1., 1., 1.))
