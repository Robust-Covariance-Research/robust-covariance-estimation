"""Comparer le seuil de troncature et la corrélation pour le portefeuille."""
from importlib import import_module

import numpy as np
from sklearn.covariance import LedoitWolf

base = import_module("experiences.03_covariance_dimension_2")
CORRELATIONS = (-0.5, 0.3, 0.8)
SEUILS = (0.5, 1., 3., 6., 12.)
LOIS = ("Normale", "Student t5", "Student t3", "Normale contaminée")


def cible(rho):
    if not -1 < rho < 1:
        raise ValueError("La corrélation doit être entre -1 et 1")
    return np.array([[1., rho * np.sqrt(1.5)], [rho * np.sqrt(1.5), 1.5]])


def simuler(rng, loi, n, sigma):
    x = rng.multivariate_normal([0, 0], sigma, size=n)
    if loi in ("Student t5", "Student t3"):
        nu = 5 if loi == "Student t5" else 3
        x *= np.sqrt((nu - 2) / rng.chisquare(nu, size=n))[:, None]
    elif loi == "Normale contaminée":
        # Chocs symétriques sur le premier actif, avec 5 % de probabilité.
        x[:, 0] += 8 * rng.choice([-1, 0, 1], size=n, p=[.025, .95, .025])
    elif loi != "Normale":
        raise ValueError("Loi inconnue")
    return x


def estimateurs(x, seuils=SEUILS):
    resultats = {"Empirique": np.cov(x, rowvar=False, ddof=1),
                 "Ledoit-Wolf": LedoitWolf().fit(x).covariance_}
    for seuil in seuils:
        resultats[f"Tronc. {seuil:g}"] = base.covariance_tronquee(x, seuil)
    return resultats


def mesures(s, sigma):
    w = base.poids_min_variance(s)
    wo = base.poids_min_variance(sigma)
    delta = s - sigma
    vrai = float(w @ sigma @ w)
    estime = float(w @ s @ w)
    optimal = float(wo @ sigma @ wo)
    borne = np.linalg.norm(delta, 2) * (w @ w)
    return {"frobenius_rel": np.linalg.norm(delta, "fro") / np.linalg.norm(sigma, "fro"),
            "spectrale_rel": np.linalg.norm(delta, 2) / np.linalg.norm(sigma, 2),
            "norme1_rel": np.linalg.norm(delta, 1) / np.linalg.norm(sigma, 1),
            "variance_vraie": vrai,
            "surcroit": vrai / optimal - 1,
            "poids1": w[0],
            "erreur_risque": abs(estime - vrai),
            "borne_risque": borne}


def experience(loi, rho, n=100, repetitions=250, graine=2026, seuils=SEUILS):
    if n < 2 or repetitions < 1:
        raise ValueError("Il faut n >= 2 et au moins une répétition")
    if any(not np.isfinite(s) or s <= 0 for s in seuils):
        raise ValueError("Les seuils doivent être positifs et finis")
    sigma = cible(rho)
    rng = np.random.default_rng(graine)
    resultats = {}
    for _ in range(repetitions):
        x = simuler(rng, loi, n, sigma)
        for nom, s in estimateurs(x, seuils).items():
            m = mesures(s, sigma)
            if m["erreur_risque"] > m["borne_risque"] + 1e-10:
                raise ArithmeticError("Borne spectrale non vérifiée")
            resultats.setdefault(nom, []).append(m)
    lignes = []
    for nom, essais in resultats.items():
        ligne = {"loi": loi, "rho": rho, "n": n, "repetitions": repetitions,
                 "methode": nom}
        for cle in essais[0]:
            ligne[cle] = float(np.mean([e[cle] for e in essais]))
        ligne["ecart_type_poids1"] = float(np.std([e["poids1"] for e in essais]))
        lignes.append(ligne)
    return lignes


def comparer():
    return [ligne for loi in LOIS for rho in CORRELATIONS for ligne in experience(loi, rho)]


if __name__ == "__main__":
    for ligne in comparer():
        print(ligne)
