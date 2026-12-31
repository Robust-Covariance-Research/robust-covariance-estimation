from importlib import import_module
import unittest

import numpy as np

base = import_module("experiences.03_covariance_dimension_2")
multi = import_module("experiences.08_multi_actifs")


class TestMultiActifs(unittest.TestCase):
    def test_reference_deux_actifs(self):
        rng = np.random.default_rng(42)
        for _ in range(100):
            x = rng.normal(size=(30, 2)) * [1, 2]
            s = np.cov(x.T)
            np.testing.assert_allclose(multi.poids(s), base.poids_min_variance(s), atol=1e-8)
        estimations = dict(multi.estimateurs(x))
        for k in (.5, 1, 3, 6, 12):
            np.testing.assert_allclose(estimations[f'T{k}_diag0'], base.covariance_tronquee(x, k))

    def test_diagonale_et_frontiere(self):
        np.testing.assert_allclose(multi.poids(np.diag([1, 2, 4])), np.array([4, 2, 1])/7)
        np.testing.assert_allclose(multi.poids([[1, 1.2], [1.2, 2]]), [1, 0])

    def test_echelle_et_prevision(self):
        s = multi.cible(20, .45)
        w = multi.poids(s)
        for c in (.2, 1e-8, 100):
            u = multi.poids(c*s)
            np.testing.assert_allclose(u, w, atol=1e-9)
            self.assertAlmostEqual((u @ (c*s) @ u)/(w @ s @ w), c)

    def test_plus_actifs_que_observations(self):
        x = np.random.default_rng(8).normal(size=(8, 20))
        for _, s in multi.estimateurs(x):
            w = multi.poids(s)
            self.assertAlmostEqual(w.sum(), 1)
            self.assertGreaterEqual(w.min(), 0)
            self.assertLess(w @ s @ w - (s @ w).min(), 1e-8)
        np.testing.assert_allclose(multi.poids(np.zeros((3, 3))), np.ones(3)/3)

    def test_groupes(self):
        s = multi.cible(10, .05)
        vol = np.sqrt(s.diagonal())
        corr = s / np.outer(vol, vol)
        self.assertAlmostEqual(corr[0, 5], .30)
        self.assertAlmostEqual(corr[0, 1], .05)

    def test_reproductibilite(self):
        for loi in multi.LOIS:
            lignes = list(multi.experience(5, 10, .05, loi, 3))
            self.assertEqual(len(lignes), 22)
            self.assertEqual(lignes, list(multi.experience(5, 10, .05, loi, 3)))
            for ligne in lignes:
                self.assertGreaterEqual(dict(zip(multi.COLONNES, ligne))['surcroit'], -1e-9)

    def test_entrees_invalides(self):
        for s in ([[1, 2], [2, 1]], [[1, 0], [1, 1]], [[np.nan]]):
            with self.assertRaises(ValueError):
                multi.poids(s)
        with self.assertRaises(ValueError):
            list(multi.experience(5, 10, .05, 'inconnue'))
