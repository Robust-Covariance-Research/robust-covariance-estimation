"""Calculer le CSV et le graphique de sensibilité de la troncature."""
import csv
from importlib import import_module
from pathlib import Path
import sys

import matplotlib.pyplot as plt

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))
exp = import_module("experiences.07_sensibilite_troncature")


def main():
    lignes = exp.comparer()
    sortie = RACINE / "docs"
    (sortie / "figures").mkdir(exist_ok=True)
    with (sortie / "sensibilite_troncature.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(lignes[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(lignes)

    fig, axes = plt.subplots(2, 2, figsize=(10, 7), layout="constrained")
    noms = ["Emp.", "LW"] + [f"{s:g}" for s in exp.SEUILS]
    for i, loi in enumerate(("Student t3", "Normale contaminée")):
        for j, (cle, titre) in enumerate((("frobenius_rel", "Erreur de Frobenius (%)"),
                                        ("surcroit", "Surcroît de variance (%)"))):
            ax = axes[i, j]
            for rho in exp.CORRELATIONS:
                serie = [r for r in lignes if r["loi"] == loi and r["rho"] == rho]
                ax.plot(range(len(noms)), [100 * r[cle] for r in serie],
                        marker="o", label=f"rho = {rho:g}")
            ax.set_xticks(range(len(noms)), noms)
            ax.axvline(1.5, color="grey", linestyle=":", alpha=.6)
            ax.set(title=loi, ylabel=titre, xlabel="Références / multiplicateur de seuil")
            ax.grid(alpha=.2)
            ax.legend(fontsize=8)
    fig.suptitle("Troncature spectrale : erreur matricielle et risque du portefeuille")
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "troncature-2026"
    chemin = sortie / "figures" / "08_sensibilite_troncature.svg"
    fig.savefig(chemin, metadata={"Date": None})
    svg = chemin.read_text(encoding="utf-8")
    chemin.write_text("".join(l.rstrip() + "\n" for l in svg.splitlines()), encoding="utf-8")
    plt.close(fig)
    print(f"{len(lignes)} résultats et un graphique générés")


if __name__ == "__main__":
    main()
