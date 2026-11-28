"""Petits tests de notre première expérience (sans pytest)."""
import unittest
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "experiences"))
from importlib import import_module
expe = import_module("01_moyenne_dimension_1")


class TestPremiereExperience(unittest.TestCase):
    def test_mom_constante(self):
        self.assertAlmostEqual(expe.median_of_means([3, 3, 3, 3], 2), 3)

    def test_mom_un_bloc(self):
        x = np.array([1., 2., 5., 8.])
        self.assertAlmostEqual(expe.median_of_means(x, 1), np.mean(x))

    def test_reproductibilite(self):
        a = expe.experience("Normale", n=20, repetitions=5, k=2)
        b = expe.experience("Normale", n=20, repetitions=5, k=2)
        for nom in a:
            np.testing.assert_array_equal(a[nom], b[nom])


if __name__ == "__main__":
    unittest.main()
