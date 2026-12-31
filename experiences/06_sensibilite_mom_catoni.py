"""Tester les paramètres de MoM et Catoni sur les mêmes tirages."""
from importlib import import_module

import numpy as np

catoni = import_module("experiences.04_catoni_dimension_1")
BLOCS = (3, 5, 10, 15, 25)
FACTEURS = (0.25, 0.5, 1.0, 2.0, 4.0)
SCENARIOS = ("Normale", "Student t5", "Student t3", "Normale contaminée")


def erreurs(loi, n=100, repetitions=300, graine=2026, blocs=BLOCS,
            facteurs=FACTEURS):
    """La cible est la moyenne 0 de la loi avant contamination."""
    if repetitions < 1 or n < 2:
        raise ValueError("Il faut au moins deux observations et une répétition")
    if any(not 1 <= k <= n for k in blocs):
        raise ValueError("Le nombre de blocs doit être compris entre 1 et n")
    if any(not np.isfinite(f) or f <= 0 for f in facteurs):
        raise ValueError("Les facteurs doivent être positifs et finis")
    rng = np.random.default_rng(graine)
    alpha = np.sqrt(2 * np.log(2 / 0.05) / n)
    resultats = {("Classique", 0): np.empty(repetitions)}
    resultats.update({("MoM", k): np.empty(repetitions) for k in blocs})
    resultats.update({("Catoni", f): np.empty(repetitions) for f in facteurs})
    for i in range(repetitions):
        if loi == "Normale contaminée":
            x = catoni.simuler(rng, "Normale", n)
            # On ajoute un choc positif à environ 5 % des observations.
            masque = rng.random(n) < 0.05
            x[masque] += 10
        else:
            x = catoni.simuler(rng, loi, n)
        resultats["Classique", 0][i] = x.mean()
        for k in blocs:
            resultats["MoM", k][i] = catoni.base.median_of_means(x, k)
        for f in facteurs:
            resultats["Catoni", f][i] = catoni.moyenne_catoni(x, f * alpha)
    return resultats


def mesures(e):
    return float(np.mean(e)), float(np.sqrt(np.mean(e**2))), float(np.quantile(np.abs(e), 0.95))


def comparer(tailles=(100, 500), repetitions=300, graine=2026):
    lignes = []
    for loi in SCENARIOS:
        for n in tailles:
            for (methode, parametre), e in erreurs(loi, n, repetitions, graine).items():
                lignes.append((loi, n, methode, parametre, *mesures(e)))
    return lignes


if __name__ == "__main__":
    for loi, n, methode, p, biais, rmse, q95 in comparer():
        print(f"{loi:20} n={n:3} {methode:10} {p:5g}  biais={biais: .4f}  RMSE={rmse:.4f}  Q95={q95:.4f}")
