"""Coût de la réduction appliquée directement à la vraie covariance."""
import csv
from importlib import import_module
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

dep = import_module("experiences.10_dependance")


def controle(corr):
    vol = np.linspace(.6, 1.6, len(corr))
    sigma = corr * np.outer(vol, vol)
    w = dep.poids(sigma)
    optimal = w @ sigma @ w
    for a in dep.ALPHAS:
        s = (1-a)*sigma + a*np.diag(sigma.diagonal())
        u = dep.poids(s)
        yield a, u @ sigma @ u/optimal - 1, u @ u


if __name__ == "__main__":
    chemin = Path(__file__).resolve().parents[1] / "docs" / "10_controle_exact.csv"
    with threadpool_limits(1), chemin.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["structure", "reduction", "surcroit", "concentration"])
        for nom, corr in dep.correlations().items():
            for ligne in controle(corr):
                writer.writerow([nom, *ligne])
