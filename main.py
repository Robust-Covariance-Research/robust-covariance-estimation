"""Résumé chiffré des simulations à présenter dans le terminal."""
from importlib import import_module

import numpy as np

from norme import erreur_absolue

moyenne = import_module("experiences.04_catoni_dimension_1")
covariance = import_module("experiences.03_covariance_dimension_2")
LOIS = ("Normale", "Student t5", "Student t3")


def main():
    repetitions = 500
    n_moyenne = 100
    n_covariance = 150
    print(f"Moyenne 1D · cible 0 · n = {n_moyenne} · {repetitions} répétitions")
    print("Catoni utilise la variance connue de la simulation.")
    print(f"{'Loi':<12} {'Estimateur':<22} {'RMSE':>9} {'Q95 abs.':>9}")
    for loi in LOIS:
        for nom, ecarts in moyenne.experience(loi, n=n_moyenne, repetitions=repetitions).items():
            rmse = np.sqrt(np.mean(ecarts**2))
            q95 = np.quantile(erreur_absolue(ecarts, 0), 0.95)
            print(f"{loi:<12} {nom:<22} {rmse:9.4f} {q95:9.4f}")

    print(f"\nCovariance 2D · n = {n_covariance} · {repetitions} répétitions")
    print(f"Matrice cible\n{covariance.SIGMA}")
    print(f"{'Loi':<12} {'Estimateur':<22} {'Frobenius':>9} {'Opérateur':>9} {'Var. du PF':>11}")
    for loi in LOIS:
        for nom, mesures in covariance.experience(loi, n=n_covariance, repetitions=repetitions).items():
            frobenius = np.mean(mesures["erreur"])
            operateur = np.mean(mesures["erreur_spectrale"])
            risque = np.mean(mesures["variance_portefeuille"])
            print(f"{loi:<12} {nom:<22} {frobenius:9.4f} {operateur:9.4f} {risque:11.4f}")


if __name__ == "__main__":
    main()
