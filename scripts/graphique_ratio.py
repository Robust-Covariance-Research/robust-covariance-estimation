"""Tracer les deux comparaisons de 09 à partir du CSV déjà calculé."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

DOCS = Path(__file__).resolve().parents[1] / "docs"
COURBES = [
    ("Empirique", "Empirique", "#536479", "o"),
    ("Ledoit-Wolf", "Ledoit-Wolf", "#a55812", "^"),
    ("T1", "Troncature médiane", "#1461b1", "s"),
    ("T1_diag0.75", "Troncature + réduction de 75 %", "#007667", "D"),
]


def tracer():
    with (DOCS / "09_ratio_dimension.csv").open(encoding="utf-8") as f:
        lignes = [r for r in csv.DictReader(f) if r["loi"] == "t3"]
    plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "ratio09"})
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.7))
    fig.subplots_adjust(bottom=.27, top=.8, wspace=.23)
    fig.suptitle("Surcroît de variance face au portefeuille oracle · Student t3", fontsize=15)
    for ax, filtre, valeur, axe, titre, legende in [
        (axes[0], "ratio", "0.1", "d", "Rapport d/n fixé à 0,1", "Nombre d’actifs"),
        (axes[1], "d", "100", "n", "Dimension fixée à 100 actifs", "Observations disponibles"),
    ]:
        for nom, texte, couleur, marque in COURBES:
            points = sorted((int(r[axe]), float(r["surcroit"])) for r in lignes
                            if r[filtre] == valeur and r["methode"] == nom)
            x, y = zip(*points)
            ax.plot(range(len(x)), y, color=couleur, marker=marque, lw=2, label=texte)
        ax.set_xticks(range(len(x)), x)
        ax.set_xlabel(legende)
        ax.set_title(titre)
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.grid(axis="y", alpha=.2)
        ax.spines[["top", "right"]].set_visible(False)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=4, frameon=False)
    chemin = DOCS / "figures/09_ratio_dimension.svg"
    fig.savefig(chemin, metadata={"Date": None})
    lignes = chemin.read_text(encoding="utf-8").splitlines()
    chemin.write_text("".join(l.rstrip() + "\n" for l in lignes), encoding="utf-8")
    plt.close(fig)


if __name__ == "__main__":
    tracer()
