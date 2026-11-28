"""Première expérience : comparer moyenne classique et Median-of-Means en dimension 1."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

N = 200
REPETITIONS = 1000
BLOCS = 10
GRAINE = 2026


def median_of_means(x, k=10):
    """Moyenne de chaque bloc, puis médiane des moyennes."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or not (1 <= k <= len(x)):
        raise ValueError("Il faut un vecteur et 1 <= k <= n.")
    return float(np.median([b.mean() for b in np.array_split(x, k)]))


def simuler(rng, loi, n):
    """Les deux lois ont une moyenne de 0 et une variance de 1."""
    if loi == "Normale":
        return rng.normal(0, 1, n)
    if loi == "Student t5":
        return rng.standard_t(5, n) / np.sqrt(5 / 3)
    raise ValueError("Loi inconnue")


def experience(loi, n=N, repetitions=REPETITIONS, k=BLOCS):
    rng = np.random.default_rng(GRAINE)
    erreurs_classique = []
    erreurs_mom = []
    for _ in range(repetitions):
        x = simuler(rng, loi, n)
        erreurs_classique.append(np.mean(x))  # La vraie moyenne vaut 0
        erreurs_mom.append(median_of_means(x, k))
    return {"Moyenne classique": np.array(erreurs_classique),
            "Median-of-Means": np.array(erreurs_mom)}


def afficher_resultats(loi, erreurs):
    print("\n" + loi)
    print(f"{'Méthode':<20} {'RMSE':>9} {'Quantile 95 %':>15}")
    for nom, e in erreurs.items():
        rmse = np.sqrt(np.mean(e ** 2))
        q95 = np.quantile(np.abs(e), 0.95)
        print(f"{nom:<20} {rmse:>9.4f} {q95:>15.4f}")


def tracer(resultats):
    fig, ax = plt.subplots(figsize=(8, 5))
    for loi, erreurs in resultats.items():
        for nom, e in erreurs.items():
            niveaux = np.linspace(0.5, 0.99, 50)
            quantiles = np.quantile(np.abs(e), niveaux)
            ax.plot(niveaux, quantiles, label=f"{loi} — {nom}")
    ax.set(xlabel="Quantile", ylabel="Erreur absolue",
           title="Erreur des estimateurs de moyenne")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    chemin = Path(__file__).resolve().parent.parent / "resultats"
    chemin.mkdir(exist_ok=True)
    fig.savefig(chemin / "comparaison_moyennes.png", dpi=150)
    plt.close(fig)
    print("\nGraphique enregistré dans resultats/comparaison_moyennes.png")


if __name__ == "__main__":
    resultats = {}
    for loi in ("Normale", "Student t5"):
        resultats[loi] = experience(loi)
        afficher_resultats(loi, resultats[loi])
    tracer(resultats)
