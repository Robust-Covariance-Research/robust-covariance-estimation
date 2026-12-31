"""Carte des écarts de variance par rapport à la troncature seule."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle
import numpy as np

DOCS = Path(__file__).resolve().parents[1] / "docs"
LIBELLES = {
    "diagonale": "Diagonale",
    "blocs_0.05": "Blocs · 0,05",
    "uniforme_0.05": "Uniforme · 0,098",
    "blocs_0.25": "Blocs · 0,25",
    "uniforme_0.25": "Uniforme · 0,298",
    "blocs_0.45": "Blocs · 0,45",
    "uniforme_0.45": "Uniforme · 0,498",
    "toeplitz": "Toeplitz",
    "toeplitz_permutee": "Toeplitz permutée",
    "facteurs": "Deux facteurs",
    "couverture": "Couverture ±0,40",
    "extreme": "Uniforme · 0,90",
}


def tracer(loi, sortie):
    with (DOCS / "10_dependance.csv").open(encoding="utf-8") as f:
        donnees = {(r["structure"], int(r["n"]), r["methode"]): r
                   for r in csv.DictReader(f) if r["loi"] == loi}
    couleurs = LinearSegmentedColormap.from_list("ecart", ["#00645e", "#f7f8fa", "#ab4019"])
    norme = Normalize(-30, 30, clip=True)
    plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "dependance10"})
    fig, axes = plt.subplots(1, 2, figsize=(12, 7.6))
    fig.subplots_adjust(left=.18, right=.98, bottom=.13, top=.80, wspace=.08)
    titre = "Student t3" if loi == "t3" else "Loi normale"
    fig.text(.025, .94, f"{titre}   /   Effet de la réduction des covariances", weight="bold", size=17)
    fig.text(.025, .895, "Écart de surcroît de variance face à T1, en points · 100 actifs · 100 tirages de validation", size=12)
    for ax, n in zip(axes, (100, 200)):
        grille = [[donnees[nom, n, "T1_"+a] for a in ("0", "0.25", "0.5", "0.75", "1")]
                  for nom in LIBELLES]
        valeurs = np.array([[100*float(r["ecart_t1"]) for r in ligne] for ligne in grille])
        ax.imshow(valeurs, norm=norme, cmap=couleurs, aspect="auto")
        ax.set_title(f"{n} observations", weight="bold", pad=10)
        ax.set_xticks(range(5), ["0 %", "25 %", "50 %", "75 %", "100 %"])
        ax.set_yticks(range(len(grille)), list(LIBELLES.values()))
        ax.tick_params(length=0, pad=6, labelleft=n == 100)
        ax.spines[:].set_visible(False)
        for (i, j), v in np.ndenumerate(valeurs):
            if grille[i][j]["retenue"] == "1":
                ax.add_patch(Rectangle((j-.47, i-.46), .94, .92, fill=False, lw=2, ec="#182336"))
            texte = f"{v:+.1f}".replace(".", ",") if abs(v) >= .05 else "0"
            ax.text(j, i, texte, ha="center", va="center", color="white" if abs(v)>19 else "#142435")
    fig.text(.025, .035, "Vert : variance réduite     •     Orange : variance accrue     •     Couleur saturée à ±30 points     •     Cadre : choix sur 50 tirages distincts", size=10)
    fig.savefig(sortie, metadata={"Date": None} if sortie.suffix == ".svg" else {})
    plt.close(fig)
    if sortie.suffix == ".svg":
        lignes = sortie.read_text(encoding="utf-8").splitlines()
        sortie.write_text("".join(l.rstrip() + "\n" for l in lignes), encoding="utf-8")


if __name__ == "__main__":
    for loi in ("t3", "normale"):
        tracer(loi, DOCS / f"figures/10_dependance_{loi}.svg")
