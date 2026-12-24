from importlib import import_module
import unittest

import numpy as np

sensibilite = import_module("experiences.06_sensibilite_mom_catoni")


class TestSensibilite(unittest.TestCase):
    def test_memes_tirages(self):
        e = sensibilite.erreurs("Normale", n=30, repetitions=5, blocs=(1, 3), facteurs=(1,))
        np.testing.assert_allclose(e["Classique", 0], e["MoM", 1])
        reference = sensibilite.catoni.experience("Normale", n=30, repetitions=5, k=3)
        np.testing.assert_allclose(e["Catoni", 1], reference["Catoni"])
        np.testing.assert_allclose(e["MoM", 3], reference["Median-of-Means"])

    def test_reproductibilite(self):
        a = sensibilite.erreurs("Normale contaminée", n=30, repetitions=5)
        b = sensibilite.erreurs("Normale contaminée", n=30, repetitions=5)
        for cle in a:
            np.testing.assert_array_equal(a[cle], b[cle])
            self.assertTrue(np.all(np.isfinite(a[cle])))

    def test_mesures(self):
        biais, rmse, q95 = sensibilite.mesures(np.array([-2., 2.]))
        self.assertEqual((biais, rmse, q95), (0., 2., 2.))

    def test_parametres_invalides(self):
        with self.assertRaises(ValueError):
            sensibilite.erreurs("Normale", n=10, blocs=(11,))
        with self.assertRaises(ValueError):
            sensibilite.erreurs("Normale", n=30, facteurs=(0,))
