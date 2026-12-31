"""Regénérer les résultats de sensibilité et les graphiques."""
import csv
from importlib import import_module
from pathlib import Path
import sys

import matplotlib.pyplot as plt

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))
sensibilite = import_module("experiences.06_sensibilite_mom_catoni")


def main():
    lignes = sensibilite.comparer()
    sortie = RACINE / "docs"
    (sortie / "figures").mkdir(exist_ok=True)
    with (sortie / "sensibilite_mom_catoni.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["loi", "n", "methode", "parametre", "biais", "rmse", "q95"])
        writer.writerows(lignes)

    fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharey="row", layout="constrained")
    for j, (methode, nom) in enumerate((("MoM", "Nombre de blocs"), ("Catoni", "Facteur de alpha"))):
        for i, (mesure, index) in enumerate((("RMSE", 5), ("Quantile 95 %", 6))):
            ax = axes[i, j]
            for loi in sensibilite.SCENARIOS:
                valeurs = [l for l in lignes if l[0] == loi and l[1] == 100 and l[2] == methode]
                ax.plot([l[3] for l in valeurs], [l[index] for l in valeurs], marker="o", label=loi)
                ref = next(l[index] for l in lignes if l[0] == loi and l[1] == 100 and l[2] == "Classique")
                ax.axhline(ref, color=ax.lines[-1].get_color(), linestyle=":", alpha=0.6)
            ax.set(xlabel=nom, ylabel=mesure, title=methode)
            ax.grid(alpha=0.2)
            if methode == "MoM":
                ax.set_xticks(sensibilite.BLOCS)
            if methode == "Catoni":
                ax.set_xscale("log", base=2)
                ax.set_xticks(sensibilite.FACTEURS, labels=[str(f) for f in sensibilite.FACTEURS])
            if i == 0 and j == 0:
                ax.legend(fontsize=8)
    fig.suptitle("Sensibilité des estimateurs (n = 100, pointillés : moyenne classique)")
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "sensibilite-2026"
    chemin = sortie / "figures" / "07_sensibilite_mom_catoni.svg"
    fig.savefig(chemin, metadata={"Date": None})
    svg = chemin.read_text(encoding="utf-8")
    chemin.write_text("".join(l.rstrip() + "\n" for l in svg.splitlines()), encoding="utf-8")
    plt.close(fig)
    print(f"{len(lignes)} lignes et un graphique générés")


if __name__ == "__main__":
    main()
