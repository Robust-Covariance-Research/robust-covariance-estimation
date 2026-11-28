"""Normes des erreurs scalaires, vectorielles et matricielles."""
import numpy as np


def erreur_absolue(estimation, cible):
    """Distance à la cible scalaire, appliquée élément par élément à un tableau."""
    return np.abs(np.asarray(estimation) - cible)


def norme_euclidienne(vecteur):
    """Racine de la somme des carrés des coordonnées."""
    if np.ndim(vecteur) != 1:
        raise ValueError("La norme euclidienne attend un vecteur.")
    return float(np.linalg.norm(vecteur, ord=2))


def norme_frobenius(matrice):
    """Racine de la somme des carrés des entrées."""
    return float(np.linalg.norm(matrice, ord="fro"))


def norme_operateur(matrice):
    """Plus grande valeur singulière de la matrice."""
    if np.ndim(matrice) != 2:
        raise ValueError("La norme opérateur attend une matrice.")
    return float(np.linalg.norm(matrice, ord=2))
