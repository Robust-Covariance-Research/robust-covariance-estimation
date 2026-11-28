"""Troisième expérience  covariance en dimension 2 et premier lien portefeuille"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from sklearn.covariance import LedoitWolf

# Deux actifs avec une covariance connue pour vérifier nos estimations
SIGMA = np.array([[1.0, 0.6], [0.6, 1.5]])


def simuler(rng, loi, n=150):
    x = rng.multivariate_normal([0, 0], SIGMA, size=n)
    if loi == "Normale":
        return x
    if loi in ("Student t5", "Student t3"):
        nu = 5 if loi == "Student t5" else 3
        return x * np.sqrt((nu - 2) / rng.chisquare(nu, size=n))[:, None]
    raise ValueError("Loi inconnue")


def covariance_tronquee(x, multiplicateur=3.0):
    """Troncature spectrale de paires inspirée de Ke et al
    Le choix du seuil est heuristique et ne reproduit pas la calibration théorique
    """
    x = np.asarray(x, dtype=float)
    if x.ndim != 2 or x.shape[0] < 2 or multiplicateur <= 0:
        raise ValueError("Il faut au moins deux observations et un seuil positif")
    i, j = np.triu_indices(len(x), k=1)
    differences = x[i] - x[j]
    intensites = np.sum(differences**2, axis=1) / 2
    seuil = multiplicateur * np.median(intensites)
    poids = np.ones_like(intensites)
    mask = intensites > 0
    poids[mask] = np.minimum(1.0, seuil / intensites[mask])
    return (differences * poids[:, None]).T @ differences / (2 * len(i))


def estimateurs(x):
    return {
        "Empirique": np.cov(x, rowvar=False, ddof=1),
        "Ledoit Wolf": LedoitWolf().fit(x).covariance_,
        "Troncature spectrale": covariance_tronquee(x),
    }


def poids_min_variance(s):
    """Solution explicite avec deux actifs  somme des poids égale à 1 et poids positifs"""
    denominateur = s[0, 0] + s[1, 1] - 2 * s[0, 1]
    w1 = 0.5 if denominateur <= 1e-12 else np.clip((s[1, 1] - s[0, 1]) / denominateur, 0, 1)
    return np.array([w1, 1 - w1])


def experience(loi, n=150, repetitions=120):
    rng = np.random.default_rng(2026)
    resultats = {nom: {"erreur": [], "erreur_spectrale": [], "variance_portefeuille": [], "poids_actif_1": []}
                for nom in ("Empirique", "Ledoit Wolf", "Troncature spectrale")}
    for _ in range(repetitions):
        x = simuler(rng, loi, n)
        for nom, s in estimateurs(x).items():
            w = poids_min_variance(s)
            resultats[nom]["erreur"].append(np.linalg.norm(s - SIGMA, ord="fro"))
            resultats[nom]["erreur_spectrale"].append(np.linalg.norm(s - SIGMA, ord=2))
            resultats[nom]["variance_portefeuille"].append(w @ SIGMA @ w)
            resultats[nom]["poids_actif_1"].append(w[0])
    return resultats


def main():
    fig, ax = plt.subplots(figsize=(8, 4.5))
    lois = ("Normale", "Student t5", "Student t3")
    erreurs = {nom: [] for nom in ("Empirique", "Ledoit Wolf", "Troncature spectrale")}
    for loi in lois:
        resultat = experience(loi)
        print("\n" + loi)
        for nom, metriques in resultat.items():
            e = np.mean(metriques["erreur"])
            risque = np.mean(metriques["variance_portefeuille"])
            erreurs[nom].append(e)
            spectrale = np.mean(metriques["erreur_spectrale"])
            stabilite = np.std(metriques["poids_actif_1"])
            print(f"{nom:22s} erreur Frobenius {e:.3f}   spectrale {spectrale:.3f}   variance vraie {risque:.3f}   variation poids {stabilite:.3f}")
    for nom, valeurs in erreurs.items():
        ax.plot(lois, valeurs, marker="o", label=nom)
    ax.set(title="Dimension 2  erreur de covariance", ylabel="Erreur de Frobenius moyenne")
    ax.grid(alpha=0.2)
    ax.legend()
    fig.tight_layout()
    sortie = Path(__file__).resolve().parent.parent / "resultats"
    sortie.mkdir(exist_ok=True)
    fig.savefig(sortie / "covariance_dimension_2.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
