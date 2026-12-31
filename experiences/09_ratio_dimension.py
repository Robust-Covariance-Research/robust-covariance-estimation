"""Mesurer le surcroît de variance à d/n fixé et à dimension fixée."""
import csv
from importlib import import_module
from pathlib import Path
import tracemalloc

import numpy as np
from sklearn.covariance import LedoitWolf
from threadpoolctl import threadpool_limits

multi = import_module("experiences.08_multi_actifs")
RATIOS = (.1, .25, .5, 1, 2)
DIMENSIONS = (10, 25, 50, 100)
COLONNES = ("loi d n ratio repetitions methode surcroit ecart_empirique "
            "ic95_bas ic95_haut biais_risque ecart_t1 ic95_t1_bas ic95_t1_haut").split()


def tronquee(x):
    """Seuil médian de 08 sans stocker les n(n-1)/2 vecteurs de taille d."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 2 or min(x.shape) < 2 or not np.isfinite(x).all():
        raise ValueError("Échantillon fini avec n et d >= 2 attendu")
    x = x - x.mean(axis=0)
    n = len(x)
    # q_ij = ||xi - xj||² / 2. La médiane exclut la diagonale.
    demi = np.sum(x*x, axis=1) / 2
    q = demi[:, None] + demi - x @ x.T
    np.maximum(q, 0, out=q)
    seuil = np.median(q[np.triu_indices(n, 1)], overwrite_input=True)
    if seuil == 0:
        return np.zeros((x.shape[1], x.shape[1]))
    np.maximum(q, seuil, out=q)
    np.divide(-seuil, q, out=q)
    # Laplacien L des poids de paires. X'LX somme les produits des écarts.
    np.fill_diagonal(q, 0)
    np.fill_diagonal(q, -q.sum(axis=1))
    s = (x.T @ q @ x) / (n*(n-1))
    return (s + s.T)/2


def mesures(x, sigma, optimal):
    t = tronquee(x)
    matrices = {
        "Empirique": np.cov(x.T),
        "Ledoit-Wolf": LedoitWolf().fit(x).covariance_,
        "T1": t,
        "T1_diag0.75": .25*t + .75*np.diag(t.diagonal()),
    }
    if np.trace(t) <= 0:
        raise ValueError("Trace nulle, remise à l'échelle impossible")
    matrices["T1_trace_oracle"] = t * (np.trace(sigma)/np.trace(t))
    for nom, s in matrices.items():
        w = multi.poids(s)
        vrai = w @ sigma @ w
        yield nom, vrai/optimal - 1, w @ s @ w / vrai - 1
    # La règle 1/d ne fournit pas de prévision de variance.
    yield "Equipondere", sigma.mean()/optimal - 1, None


def intervalle(ecarts):
    """Intervalle Monte-Carlo ponctuel par approximation normale."""
    moyenne = np.mean(ecarts)
    marge = 1.96 * np.std(ecarts, ddof=1) / np.sqrt(len(ecarts))
    return moyenne, moyenne - marge, moyenne + marge


def experience(d, loi, repetitions=100, graine=2028):
    if loi not in ("normale", "t3") or repetitions < 2 or d not in DIMENSIONS:
        raise ValueError("Choisir une dimension de la grille, normale ou t3 et au moins 2 essais")
    rng = np.random.default_rng([graine, d, int(loi == "t3")])
    sigma = multi.cible(d, .05)
    racine = np.linalg.cholesky(sigma)
    oracle = multi.poids(sigma)
    optimal = oracle @ sigma @ oracle
    tailles = [round(d/q) for q in RATIOS]
    essais = {}
    for _ in range(repetitions):
        x = rng.standard_normal((max(tailles), d)) @ racine.T
        if loi == "t3":
            x /= np.sqrt(rng.chisquare(3, (len(x), 1)))
        # Fenêtres emboîtées pour comparer les tailles sur un même tirage.
        for n in tailles:
            for nom, risque, biais in mesures(x[:n], sigma, optimal):
                essais.setdefault((n, nom), []).append((risque, biais))
    for (n, nom), valeurs in essais.items():
        risque, biais = np.array(valeurs, dtype=float).T
        reference = np.array(essais[n, "Empirique"])[:, 0]
        yield [loi, d, n, d/n, repetitions, nom, risque.mean(),
               *intervalle(risque-reference), None if nom == "Equipondere" else biais.mean(),
               *intervalle(risque - np.array(essais[n, "T1"])[:, 0])]


def pic_memoire():
    x = np.random.default_rng(2028).normal(size=(1000, 100))
    tracemalloc.start()
    try:
        tronquee(x)
        return tracemalloc.get_traced_memory()[1] / 2**20
    finally:
        tracemalloc.stop()


if __name__ == "__main__":
    with threadpool_limits(1):
        print(f"Pic tracé T1 à n=1000, d=100 : {pic_memoire():.2f} Mio", flush=True)
        lignes = []
        for loi in ("normale", "t3"):
            for d in DIMENSIONS:
                lignes.extend(experience(d, loi))
                print(loi, d, flush=True)
        chemin = Path(__file__).resolve().parents[1] / "docs" / "09_ratio_dimension.csv"
        with chemin.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(COLONNES)
            writer.writerows(lignes)
