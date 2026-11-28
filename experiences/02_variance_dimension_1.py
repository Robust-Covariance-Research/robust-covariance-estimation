"""Deuxième expérience  la variance en dimension 1"""
import numpy as np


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


def experience(loi, n=200, repetitions=300, k=10, graine=2026):
    rng = np.random.default_rng(graine)
    erreurs = {"Variance classique": [], "Médiane des variances": []}
    for _ in range(repetitions):
        x = simuler(rng, loi, n)
        erreurs["Variance classique"].append(np.var(x, ddof=1) - 1)
        erreurs["Médiane des variances"].append(variance_blocs(x, k) - 1)
    return {nom: np.array(valeurs) for nom, valeurs in erreurs.items()}


def main():
    for loi in ("Normale", "Student t5", "Student t3"):
        erreurs = experience(loi)
        print("\n" + loi + "   vraie variance = 1")
        for methode, e in erreurs.items():
            rmse = np.sqrt(np.mean(e**2))
            q95 = np.quantile(np.abs(e), 0.95)
            print(f"{methode:23s} RMSE {rmse:.3f}   erreur 95 % {q95:.3f}")


if __name__ == "__main__":
    main()
