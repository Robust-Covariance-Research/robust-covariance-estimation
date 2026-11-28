"""Regarder la borne de Median-of-Means sur des simulations Student t5."""
import numpy as np


def test_borne(delta, n=600, repetitions=1000, graine=2026):
    """Théorème de Lugosi et Mendelson avec blocs de même taille."""
    if not 0 < delta < 1:
        raise ValueError("delta doit être entre 0 et 1")
    k = int(np.ceil(8 * np.log(1 / delta)))
    m = n // k
    if m < 2:
        raise ValueError("Pas assez d'observations pour le nombre de blocs")

    rng = np.random.default_rng(graine)
    depassements = 0
    rayon = 2 / np.sqrt(m)  # vraie variance = 1

    for _ in range(repetitions):
        # On utilise k * m observations avec des blocs indépendants de taille m.
        x = rng.standard_t(5, size=k * m) / np.sqrt(5 / 3)
        mom = np.median(x.reshape(k, m).mean(axis=1))
        depassements += abs(mom) > rayon

    return k, m, rayon, depassements / repetitions, np.exp(-k / 8)


if __name__ == "__main__":
    print("Student t5  moyenne 0  variance 1")
    print("On compare les dépassements observés à la borne théorique")
    for delta in (0.10, 0.05, 0.01):
        k, m, rayon, observe, borne = test_borne(delta)
        print(f"delta {delta:.2f}  blocs {k:2d}  taille {m:2d}  "
              f"seuil {rayon:.3f}  observé {observe:.3f}  borne {borne:.3f}")
    print("Cette simulation ne remplace pas une preuve mathématique")
