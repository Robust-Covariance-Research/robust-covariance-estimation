"""Regénérer les six premiers graphiques du projet."""

from importlib import import_module
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))

moyenne = import_module("experiences.04_catoni_dimension_1")
variance = import_module("experiences.02_variance_dimension_1")
covariance = import_module("experiences.03_covariance_dimension_2")

LOIS = ("Normale", "Student t5", "Student t3")
GRAINE = 2026
REPETITIONS = 500
SORTIE = RACINE / "docs" / "figures"
SORTIE.mkdir(parents=True, exist_ok=True)


def mesures_moyenne():
    resultats = {}
    for loi in LOIS:
        essais = moyenne.experience(loi, n=100, repetitions=REPETITIONS, graine=GRAINE)
        resultats[loi] = {nom: (
            float(np.sqrt(np.mean(erreurs**2))),
            float(np.quantile(np.abs(erreurs), 0.95)),
        ) for nom, erreurs in essais.items()}
    return resultats


def mesures_variance():
    resultats = {}
    for loi in LOIS:
        essais = variance.experience(loi, n=200, repetitions=REPETITIONS, graine=GRAINE)
        resultats[loi] = {nom: float(np.sqrt(np.mean(erreurs**2)))
                         for nom, erreurs in essais.items()}
    return resultats


def mesures_covariance():
    resultats = {}
    for loi in LOIS:
        essais = covariance.experience(loi, n=150, repetitions=REPETITIONS, graine=GRAINE)
        resultats[loi] = {nom: (
            float(np.mean(valeurs["erreur"])),
            float(np.mean(valeurs["variance_portefeuille"])),
            float(np.std(valeurs["poids_actif_1"])),
        ) for nom, valeurs in essais.items()}
    return resultats


def tracer(nom_fichier, titre, axe_y, courbes):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for nom, valeurs in courbes.items():
        ax.plot(LOIS, valeurs, marker="o", linewidth=2, label=nom)
    ax.set_title(titre)
    ax.set_ylabel(axe_y)
    ax.grid(axis="y", alpha=0.2)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(SORTIE / (nom_fichier + ".png"), dpi=150)
    fig.savefig(SORTIE / (nom_fichier + ".svg"))
    plt.close(fig)


def main():
    m = mesures_moyenne()
    v = mesures_variance()
    c = mesures_covariance()

    moyennes = tuple(m[LOIS[0]])
    variances = tuple(v[LOIS[0]])
    matrices = tuple(c[LOIS[0]])

    tracer("01_moyenne_rmse", "Moyenne en dimension 1", "RMSE",
           {nom: [m[loi][nom][0] for loi in LOIS] for nom in moyennes})
    tracer("02_moyenne_q95", "Erreurs élevées sur la moyenne", "Quantile 95 %",
           {nom: [m[loi][nom][1] for loi in LOIS] for nom in moyennes})
    tracer("03_variance_rmse", "Variance en dimension 1", "RMSE",
           {nom: [v[loi][nom] for loi in LOIS] for nom in variances})
    tracer("04_covariance_frobenius", "Covariance en dimension 2", "Erreur de Frobenius",
           {nom: [c[loi][nom][0] for loi in LOIS] for nom in matrices})
    tracer("05_portefeuille_risque", "Portefeuille minimum variance", "Variance vraie",
           {nom: [c[loi][nom][1] for loi in LOIS] for nom in matrices})
    tracer("06_stabilite_poids", "Stabilité des poids en dimension 2", "Écart-type du poids 1",
           {nom: [c[loi][nom][2] for loi in LOIS] for nom in matrices})
    print("Six graphiques enregistrés dans docs/figures")


if __name__ == "__main__":
    main()
