"""Tests simples pour vérifier les expériences après chaque modification."""

from importlib import import_module
import unittest

import numpy as np

moyenne = import_module("experiences.01_moyenne_dimension_1")
variance = import_module("experiences.02_variance_dimension_1")
covariance = import_module("experiences.03_covariance_dimension_2")
catoni = import_module("experiences.04_catoni_dimension_1")
borne = import_module("experiences.05_borne_mom")
normes = import_module("norme")


class TestEstimateurs(unittest.TestCase):
    def test_median_of_means(self):
        self.assertEqual(moyenne.median_of_means([0, 1, 0, 1, 0, 10], 3), 0.5)

    def test_catoni(self):
        self.assertAlmostEqual(catoni.moyenne_catoni([-2, 0, 2], 0.3), 0)

    def test_variance_constante(self):
        self.assertEqual(variance.variance_blocs(np.ones(20), 5), 0)

    def test_covariance_psd(self):
        x = covariance.simuler(np.random.default_rng(10), "Student t5", n=30)
        estimation = covariance.covariance_tronquee(x)
        np.testing.assert_allclose(estimation, estimation.T)
        self.assertGreaterEqual(np.linalg.eigvalsh(estimation).min(), -1e-10)

    def test_poids_portefeuille(self):
        poids = covariance.poids_min_variance(covariance.SIGMA)
        self.assertAlmostEqual(poids.sum(), 1)
        self.assertTrue(np.all(poids >= 0))

    def test_normes(self):
        a = np.diag([-3.0, 2.0])
        self.assertAlmostEqual(normes.norme_frobenius(a), np.sqrt(13))
        self.assertAlmostEqual(normes.norme_operateur(a), 3)

    def test_borne_mom(self):
        k, m, rayon, observe, majorant = borne.test_borne(
            0.05, n=200, repetitions=20
        )
        self.assertLessEqual(k * m, 200)
        self.assertLessEqual(majorant, 0.05)
        self.assertTrue(0 <= observe <= 1)
        self.assertGreater(rayon, 0)

    def test_reproductibilite(self):
        a = moyenne.experience("Normale", n=20, repetitions=5, k=2)
        b = moyenne.experience("Normale", n=20, repetitions=5, k=2)
        for nom in a:
            np.testing.assert_array_equal(a[nom], b[nom])


if __name__ == "__main__":
    unittest.main()
