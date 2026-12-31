# Estimation robuste de la covariance

Projet de recherche d’Enrique Jara Ron et Thomas Degardin

On commence par des expériences simples en dimension 1 pour comprendre les estimateurs. Ensuite, on passe à la covariance en dimension 2, puis à plusieurs actifs.

L'objectif est de voir dans quelles situations les méthodes robustes sont utiles. On veut aussi comprendre si une meilleure covariance permet vraiment de construire des portefeuilles moins risqués.

Le [rapport de recherche](docs/RAPPORT_RECHERCHE.md) retrace les expériences 01 à 10 et les limites des simulations jusqu'à 100 actifs. Dans VS Code sous Windows, utiliser **Ctrl + Maj + V** pour lire les formules et les tableaux en aperçu.

## Reprendre la recherche

- [Bilan des expériences 06 à 10](docs/BILAN_2026-12-31.md) et [répartition proposée pour les étapes 11 à 22](docs/PLAN_IMPLEMENTATION.md#feuille-de-route-des-expériences-11-à-22).
- [08 · Allocation de 5 à 100 actifs](experiences/08_multi_actifs.py) et [contrôle sur 200 nouveaux tirages](docs/08_controle_t3.csv).
- [09 · Dimension et nombre d’observations](experiences/09_ratio_dimension.py) et [graphique comparatif](docs/figures/09_ratio_dimension.svg).
- [10 · Structures de dépendance](experiences/10_dependance.py) et cartes de validation sous [Student t3](docs/figures/10_dependance_t3.svg) et [loi normale](docs/figures/10_dependance_normale.svg).

Les [commandes de reproduction](docs/RAPPORT_RECHERCHE.md#reproduction-depuis-la-racine) permettent de recalculer les résultats. Pour vérifier le code sans régénérer les exports, lancer `python -m unittest discover -s tests` depuis la racine.

## Structure du dépôt

| Emplacement | Contenu |
| --- | --- |
| `main.py` | Résumé chiffré pour le terminal |
| `norme.py` | Erreur absolue et normes euclidienne, de Frobenius et opérateur |
| `experiences/` | Estimateurs et simulations Python |
| `scripts/` | Génération des graphiques et contrôles numériques |
| `tests/` | Tests des estimateurs, optimisations et protocoles |
| `notebooks/` | Démonstration interactive et vérifications numériques |
| `docs/` | Rapports, plan, tableaux CSV et graphiques dans `figures/` |

## Nos premières expériences

**01 — Moyenne en dimension 1**

On compare la moyenne classique et Median-of-Means sur des données normales et Student t5. On regarde la RMSE et les quantiles d'erreur.

**02 — Variance en dimension 1**

On compare la variance classique et une médiane de variances calculées par blocs. C'est un test exploratoire, pas l'estimateur de covariance MoM exact de l'article 3.

**03 — Covariance en dimension 2**

On simule deux actifs avec une vraie covariance connue. On compare la covariance empirique, Ledoit-Wolf et la troncature spectrale inspirée de l'article 3.

On regarde aussi la variance d'un petit portefeuille minimum-variance et la stabilité de ses poids. Le seuil de troncature est encore un réglage simple et pas la méthode adaptative de l'article.

**04 — Estimateur de Catoni**

On revient à la dimension 1 pour comparer Catoni, Median-of-Means et la moyenne classique sur les lois normale, Student t5 et Student t3.

La variance est connue dans cette simulation. Le paramètre de Catoni est donc fixé avec cette information et ne correspond pas encore à un calibrage pratique sur des données réelles.

**05 — Borne de Median-of-Means**

On simule plusieurs échantillons Student t5 et on compte les dépassements d'une borne théorique. C'est une vérification expérimentale, pas une preuve.

## Lancer le projet depuis WSL

Dans un terminal WSL, ouvre le dossier qui contient `main.py`. Si
`python3 -m venv` échoue sous Ubuntu ou Debian, installe `python3-venv`
avec `sudo apt install python3-venv`.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
# Pour ne lancer qu'une expérience
python -m experiences.04_catoni_dimension_1
python -m experiences.03_covariance_dimension_2
```

Après la première installation, il suffit de retourner dans le dossier, de
réactiver l'environnement avec `source .venv/bin/activate` et de lancer le
script voulu.

## Démonstration et vérifications

`main.py` affiche un comparatif chiffré dans le terminal. Les estimateurs et les
simulations résident dans `experiences/`. Les fonctions de `norme.py` mesurent
la distance à la cible scalaire ou la norme d'un écart vectoriel ou matriciel.

```bash
python -m pip install -r requirements-notebook.txt
code .
```

Dans VS Code, ouvre le dépôt dans WSL avec les extensions Python et Jupyter.
Pour chaque notebook, sélectionne le noyau `.venv/bin/python` puis clique sur
**Run All**. `jupyter lab` permet aussi d'ouvrir les notebooks dans un navigateur.

- [Démonstration](notebooks/demonstration.ipynb). Tableaux et graphiques pour la moyenne,
  la variance et la covariance, avec les paramètres en première cellule et
  l'exemple yfinance activable en dernière cellule.
- [Vérifications](notebooks/tests.ipynb). Assertions sur les normes, les estimateurs, la
  borne MoM et les poids du portefeuille.

Pour la covariance, la norme de Frobenius agrège les écarts des entrées et la
norme opérateur donne la plus grande valeur singulière de l'écart. Le notebook
affiche aussi les erreurs relatives à la norme de la matrice cible. L'exemple
yfinance utilise la covariance empirique comme référence sur des rendements réels.

## Premiers graphiques

On a regroupé les six premiers plots dans [nos graphiques commentés](docs/RESULTATS_GRAPHIQUES.md). On regarde les erreurs sur la moyenne, la variance et la covariance, puis le risque du portefeuille et la stabilité des poids.

![Erreur de covariance en dimension 2](docs/figures/04_covariance_frobenius.svg)

![Stabilité des poids du portefeuille](docs/figures/06_stabilite_poids.svg)

Pour les refaire en PNG ou en SVG, il suffit de lancer `python scripts/generer_graphiques.py` après avoir installé `requirements-notebook.txt`.

Les tests Python sont également disponibles avec `python -m unittest discover -s tests`.

## Le lien avec l'optimisation de portefeuille

Pour un portefeuille de poids `w`, le risque dépend de la covariance selon `w.T @ Sigma @ w`.

On veut comprendre si une covariance moins sensible aux rendements extrêmes permet d'avoir des poids plus stables et une volatilité réalisée plus faible. Mais une meilleure estimation statistique ne garantit pas toujours un meilleur portefeuille.

Les résultats principaux reposent sur des simulations. L’exemple yfinance
illustre le calcul sur des rendements réels. Les changements de régime et les
coûts de rebalancement seront étudiés lors d’un backtest.

Voir le [rapport de résultats](docs/RAPPORT_RESULTATS.md), le
[plan d'implémentation](docs/PLAN_IMPLEMENTATION.md) et les
[questions à creuser](docs/QUESTIONS_A_CREUSER.md).

### Sensibilité des paramètres

On a ensuite fait varier le nombre de blocs de MoM et le réglage de Catoni, sur les mêmes tirages et avec un scénario de contamination. Voir [les résultats et le graphique](docs/SENSIBILITE_MOM_CATONI.md).

### Sensibilité de la covariance et du portefeuille

On fait varier le seuil de troncature et la corrélation, puis on compare les erreurs matricielles au risque du portefeuille. Voir [l'expérience et ses résultats](docs/SENSIBILITE_TRONCATURE.md).
