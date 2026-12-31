from importlib import import_module
import unittest
from unittest.mock import patch

import numpy as np
from scripts.controle_dependance import controle

dep = import_module("experiences.10_dependance")


class TestDependance(unittest.TestCase):
    def test_sans_bruit(self):
        for nom, corr in dep.correlations().items():
            for a, cout, concentration in controle(corr[:10, :10]):
                self.assertGreaterEqual(cout, -1e-10)
                self.assertGreaterEqual(concentration, .1 - 1e-10)
                if a == 0 or nom == "diagonale":
                    self.assertAlmostEqual(cout, 0)

    def test_correlations_valides(self):
        formes = dep.correlations()
        self.assertEqual(len(formes), 12)
        for nom, c in formes.items():
            with self.subTest(nom=nom):
                np.testing.assert_allclose(c, c.T)
                np.testing.assert_allclose(c.diagonal(), np.ones(100))
                self.assertGreater(np.linalg.eigvalsh(c).min(), 0)
        self.assertLess(formes["couverture"][0, 1], 0)
        np.testing.assert_allclose(np.linalg.eigvalsh(formes["toeplitz"]),
                                   np.linalg.eigvalsh(formes["toeplitz_permutee"]))

    def test_moyennes_appariees_et_reference_09(self):
        formes = dep.correlations()
        indices = np.triu_indices(100, 1)
        for rho in (.05, .25, .45):
            blocs = formes[f"blocs_{rho}"]
            uniforme = formes[f"uniforme_{rho}"]
            self.assertAlmostEqual(blocs[indices].mean(), uniforme[indices].mean())
            vol = np.linspace(.6, 1.6, 100)
            np.testing.assert_allclose(blocs*np.outer(vol, vol), dep.ratio.multi.cible(100, rho))

    def test_extremites_reduction(self):
        x = np.random.default_rng(42).normal(size=(30, 5))
        s = dict(dep.estimateurs(x))
        np.testing.assert_allclose(s["T1_0"], dep.ratio.tronquee(x))
        np.testing.assert_allclose(s["T1_1"], np.diag(s["T1_0"].diagonal()))
        np.testing.assert_allclose(s["T1_0.75"], .25*s["T1_0"] + .75*s["T1_1"])

    def test_validation_ne_modifie_pas_le_choix(self):
        def resultats(a, b):
            return {n: {"T1_0": [(a, 0, 1)]*2, "T1_1": [(b, 0, 1)]*2}
                    for n in dep.TAILLES}

        with patch.object(dep, "simuler", side_effect=[resultats(2, 1), resultats(1, 3)]):
            lignes = list(dep.experience("test", np.eye(3), "t3", 2, 2))
        choix = [r for r in (dict(zip(dep.COLONNES, l)) for l in lignes) if r["retenue"]]
        self.assertEqual(len(choix), 2)
        for r in choix:
            self.assertEqual(r["methode"], "T1_1")
            self.assertEqual(r["ecart_t1"], 2)

    def test_simulation_reproductible(self):
        for loi in ("normale", "t3"):
            lignes = list(dep.experience("test", np.eye(5), loi, 2, 3))
            self.assertEqual(lignes, list(dep.experience("test", np.eye(5), loi, 2, 3)))
            self.assertEqual(len(lignes), 16)
