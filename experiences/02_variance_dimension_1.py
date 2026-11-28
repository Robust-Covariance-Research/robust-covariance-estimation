"""Deuxième expérience  la variance en dimension 1"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def simuler(rng, loi, n):
    if loi == "Normale":
        return rng.normal(size=n)
    if loi == "Student t5":
        return rng.standard_t(5, size=n) / np.sqrt(5 / 3)
    if loi == "Student t3":
        return rng.standard_t(3, size=n) / np.sqrt(3)
    raise ValueError("Loi inconnue")


def variance_blocs(x, k=10):
    """Médiane des variances calculées dans k blocs  première idée simple"""
    blocs = np.array_split(np.asarray(x, dtype=float), k)
    if len(blocs) < 1 or any(len(bloc) < 2 for bloc in blocs):
        raise ValueError("Chaque bloc doit contenir au moins deux valeurs")
    return float(np.median([np.var(bloc, ddof=1) for bloc in blocs]))


def experience(loi, n=200, repetitions=300, k=10):
    rng = np.random.default_rng(2026)
    erreurs = {"Variance classique": [], "Médiane des variances": []}
    for _ in range(repetitions):
        x = simuler(rng, loi, n)
        erreurs["Variance classique"].append(np.var(x, ddof=1) - 1)
        erreurs["Médiane des variances"].append(variance_blocs(x, k) - 1)
    return {nom: np.array(valeurs) for nom, valeurs in erreurs.items()}


def main():
    fig, ax = plt.subplots(figsize=(8, 5))
    for loi in ("Normale", "Student t5", "Student t3"):
        erreurs = experience(loi)
        print("\n" + loi + "   vraie variance = 1")
        for methode, e in erreurs.items():
            rmse = np.sqrt(np.mean(e**2))
            q95 = np.quantile(np.abs(e), 0.95)
            print(f"{methode:23s} RMSE {rmse:.3f}   erreur 95 % {q95:.3f}")
            q = np.linspace(0.5, 0.99, 50)
            ax.plot(q, np.quantile(np.abs(e), q), label=f"{loi}  {methode}")
    ax.set(xlabel="Quantile", ylabel="Erreur absolue de variance", title="Dimension 1  estimation de variance")
    ax.grid(alpha=0.2)
    ax.legend(fontsize=7)
    fig.tight_layout()
    sortie = Path(__file__).resolve().parent.parent / "resultats"
    sortie.mkdir(exist_ok=True)
    fig.savefig(sortie / "variance_dimension_1.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
