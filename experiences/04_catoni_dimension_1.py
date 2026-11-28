"""Comparer la moyenne classique, Median-of-Means et Catoni en dimension 1."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
base = import_module("01_moyenne_dimension_1")


def psi_catoni(u):
    """Fonction d'influence de Catoni utilisée dans l'article 2."""
    u = np.asarray(u, dtype=float)
    return np.where(u >= 0, np.log1p(u + u**2 / 2),
                    -np.log1p(-u + u**2 / 2))


def moyenne_catoni(x, alpha):
    """Résout somme psi(alpha * (x - theta)) = 0 par dichotomie."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or len(x) == 0 or not np.all(np.isfinite(x)):
        raise ValueError("Il faut un vecteur de valeurs finies")
    if not np.isfinite(alpha) or alpha <= 0:
        raise ValueError("alpha doit être positif")

    bas, haut = float(x.min()), float(x.max())
    for _ in range(60):
        milieu = (bas + haut) / 2
        score = np.sum(psi_catoni(alpha * (x - milieu)))
        if score > 0:
            bas = milieu
        else:
            haut = milieu
    return (bas + haut) / 2


def simuler(rng, loi, n):
    if loi in ("Normale", "Student t5"):
        return base.simuler(rng, loi, n)
    if loi == "Student t3":
        return rng.standard_t(3, size=n) / np.sqrt(3)
    raise ValueError("Loi inconnue")


def experience(loi, n=200, repetitions=300, k=10, delta=0.05):
    rng = np.random.default_rng(2026)
    # Dans les simulations on connaît la variance, elle vaut 1.
    # Ce choix d'alpha est un premier réglage, pas une méthode adaptative.
    alpha = np.sqrt(2 * np.log(2 / delta) / n)
    erreurs = {"Moyenne classique": [], "Median-of-Means": [], "Catoni": []}
    for _ in range(repetitions):
        x = simuler(rng, loi, n)
        erreurs["Moyenne classique"].append(float(np.mean(x)))
        erreurs["Median-of-Means"].append(base.median_of_means(x, k))
        erreurs["Catoni"].append(moyenne_catoni(x, alpha))
    return {nom: np.array(valeurs) for nom, valeurs in erreurs.items()}


if __name__ == "__main__":
    for loi in ("Normale", "Student t5", "Student t3"):
        print("\n" + loi + "  vraie moyenne = 0")
        for nom, erreurs in experience(loi).items():
            rmse = np.sqrt(np.mean(erreurs**2))
            q95 = np.quantile(np.abs(erreurs), 0.95)
            print(f"{nom:20s}  RMSE {rmse:.4f}  erreur à 95 % {q95:.4f}")
