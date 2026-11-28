"""Tests simples des expériences Catoni et borne MoM."""
import importlib.util
from pathlib import Path
import unittest
import numpy as np


DOSSIER = Path(__file__).resolve().parent.parent / "experiences"


def charger(nom):
    spec = importlib.util.spec_from_file_location(nom, DOSSIER / (nom + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


catoni = charger("04_catoni_dimension_1")
borne = charger("05_borne_mom")


class TestSuite(unittest.TestCase):
    def test_catoni_constante(self):
        self.assertAlmostEqual(catoni.moyenne_catoni([3, 3, 3], 0.2), 3)

    def test_catoni_symetrie(self):
        self.assertAlmostEqual(catoni.moyenne_catoni([-2, 0, 2], 0.3), 0)

    def test_catoni_fini_avec_valeur_extreme(self):
        self.assertTrue(np.isfinite(catoni.moyenne_catoni([1, 1, 1, 1000], 0.2)))

    def test_borne_parametres(self):
        k, m, rayon, observe, majorant = borne.test_borne(0.05, n=200, repetitions=20)
        self.assertGreaterEqual(k * m, 2)
        self.assertLessEqual(majorant, 0.05)
        self.assertGreater(rayon, 0)
        self.assertTrue(0 <= observe <= 1)


if __name__ == "__main__":
    unittest.main()
