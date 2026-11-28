# Recherche — Covariance robuste et portefeuille

Projet avec Thomas, encadré par Sirine.

## Ce qu'on cherche à comprendre

On veut savoir si une estimation robuste de la covariance aide à construire des portefeuilles moins risqués et plus stables, surtout quand les marchés connaissent des rendements extrêmes ou des changements de volatilité.

On commence très simplement, puis on ajoute les difficultés une par une. Le but est d'**explorer**, pas de chercher à tout prix à montrer qu'une méthode est meilleure.

## Première expérience : moyenne en dimension 1

On simule 200 observations et on répète l'expérience 1 000 fois :
- une loi normale ;
- une loi Student t5, qui a des queues plus lourdes.

Les deux lois ont une moyenne de 0 et une variance de 1. On compare :
- la moyenne classique ;
- Median-of-Means (on fait 10 blocs, puis on prend la médiane de leurs moyennes).

On regarde la RMSE, le quantile à 95 % de l'erreur absolue et le graphique des quantiles d'erreur.

### Pour lancer

```bash
pip install -r requirements.txt
python experiences/01_moyenne_dimension_1.py
```

Le graphique sera enregistré dans `resultats/comparaison_moyennes.png`.

## Et après ?

1. Faire varier la taille de l'échantillon, les distributions (dont Student t3) et le nombre de blocs.
2. Vérifier expérimentalement des bornes sub-gaussiennes, **en respectant leurs hypothèses**.
3. Passer de la moyenne à la variance, puis à la matrice de covariance.
4. Comparer la covariance empirique, Ledoit-Wolf et les estimateurs robustes des articles.
5. Refaire le socle matriciel en C++ et le relier à Python avec pybind11, comme prévu dans notre plan.
6. Tester beaucoup de situations, puis passer aux données financières et aux portefeuilles minimum-variance.
7. Regarder la volatilité réalisée, la stabilité des poids, le turnover, les frais et les changements de régime.

**Important :** une meilleure estimation statistique ne garantit pas forcément un meilleur portefeuille.

Voir [notre plan d'implémentation](PLAN_IMPLEMENTATION.md).
