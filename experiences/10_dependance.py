"""Effet de la forme des corrélations sur le choix du shrinkage."""
import csv
from importlib import import_module
from pathlib import Path

import numpy as np
from sklearn.covariance import LedoitWolf
from threadpoolctl import threadpool_limits

ratio = import_module("experiences.09_ratio_dimension")
poids = ratio.multi.poids
ALPHAS = (0, .25, .5, .75, 1)
TAILLES = (100, 200)
COLONNES = ("structure rho_moyenne loi d n calibration validation methode "
            "surcroit_calibration retenue surcroit biais_risque concentration "
            "ecart_t1 ic95_bas ic95_haut").split()


def correlations():
    """Les témoins uniformes ont la même moyenne hors diagonale que les blocs."""
    i = np.arange(100)
    identite = np.eye(100)
    groupes = i % 5
    formes = {"diagonale": identite}
    for rho in (.05, .25, .45):
        bloc = rho + .25*(groupes[:, None] == groupes) + (.75-rho)*identite
        moyenne = rho + .25*19/99
        formes[f"blocs_{rho}"] = bloc
        formes[f"uniforme_{rho}"] = moyenne + (1-moyenne)*identite
    formes["toeplitz"] = .8 ** np.abs(i[:, None] - i)
    # Même graphe de dépendance, ordre des volatilités différent.
    perm = np.random.default_rng(42).permutation(100)
    formes["toeplitz_permutee"] = formes["toeplitz"][np.ix_(perm, perm)]
    charges = np.column_stack((.3 + .1*groupes, .35*np.cos(2*np.pi*groupes/5)))
    facteurs = charges @ charges.T
    formes["facteurs"] = facteurs + np.diag(1-facteurs.diagonal())
    signes = np.where(i % 2, -1, 1)
    formes["couverture"] = .6*identite + .4*np.outer(signes, signes)
    formes["extreme"] = .9 + .1*identite
    return formes


def estimateurs(x):
    t = ratio.tronquee(x)
    diag = np.diag(t.diagonal())
    for a in ALPHAS:
        yield f"T1_{a:g}", (1-a)*t + a*diag
    yield "Empirique", np.cov(x.T)
    yield "Ledoit-Wolf", LedoitWolf().fit(x).covariance_


def simuler(sigma, loi, repetitions, graine):
    """Même bruit de base entre structures et fenêtres emboîtées."""
    d = len(sigma)
    rng = np.random.default_rng([graine, int(loi == "t3")])
    racine = np.linalg.cholesky(sigma)
    oracle = poids(sigma)
    optimal = oracle @ sigma @ oracle
    essais = {n: {} for n in TAILLES}
    for _ in range(repetitions):
        x = rng.standard_normal((max(TAILLES), d)) @ racine.T
        if loi == "t3":
            x /= np.sqrt(rng.chisquare(3, (len(x), 1)))
        for n in TAILLES:
            for nom, s in estimateurs(x[:n]):
                w = poids(s)
                vrai = w @ sigma @ w
                essais[n].setdefault(nom, []).append(
                    (vrai/optimal-1, w @ s @ w/vrai-1, w @ w))
            essais[n].setdefault("Equipondere", []).append((sigma.mean()/optimal-1, 0, 1/d))
    return essais


def experience(nom, corr, loi, calibration=50, validation=100):
    if loi not in ("normale", "t3") or calibration < 1 or validation < 2:
        raise ValueError("Loi ou nombre de répétitions invalide")
    d = len(corr)
    vol = np.linspace(.6, 1.6, d)
    sigma = corr * np.outer(vol, vol)
    moyenne = corr[np.triu_indices(d, 1)].mean()
    apprentissage = simuler(sigma, loi, calibration, 2029)
    controle = simuler(sigma, loi, validation, 2030)
    for n in TAILLES:
        scores = {m: np.mean(np.array(v)[:, 0]) for m, v in apprentissage[n].items()}
        choix = min((m for m in scores if m.startswith("T1_")), key=scores.get)
        reference = np.array(controle[n]["T1_0"])[:, 0]
        for methode, v in controle[n].items():
            r, biais, concentration = np.array(v).T
            yield [nom, moyenne, loi, d, n, calibration, validation, methode,
                   scores[methode], int(methode == choix), r.mean(),
                   None if methode == "Equipondere" else biais.mean(), concentration.mean(),
                   *ratio.intervalle(r-reference)]


if __name__ == "__main__":
    lignes = []
    with threadpool_limits(1):
        for nom, corr in correlations().items():
            for loi in ("t3", "normale"):
                lignes.extend(experience(nom, corr, loi))
            print(nom, flush=True)
    chemin = Path(__file__).resolve().parents[1] / "docs" / "10_dependance.csv"
    with chemin.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(COLONNES)
        writer.writerows(lignes)
