# Estimation robuste de la covariance

Projet de recherche avec Thomas

On commence par des expériences toutes simples en dimension 1 puis on passe à la covariance en dimension 2

Le but est de voir comment les estimateurs se comportent selon les distributions et ensuite de relier ça au risque des portefeuilles

On ne cherche pas à montrer que les méthodes robustes gagnent tout le temps

## Ce qu on a commencé

### 1 Moyenne en dimension 1

On simule des données normales et Student t5

On compare la moyenne classique et Median of Means

On regarde la RMSE et les quantiles des erreurs

### 2 Variance en dimension 1

On garde une vraie variance égale à 1 et on teste normale Student t5 puis Student t3

On compare la variance classique avec la médiane des variances calculées dans plusieurs blocs

C est juste une première idée simple pour explorer la robustesse et pas une reproduction exacte de l estimateur de covariance MoM de l article 3

### 3 Covariance en dimension 2

On simule les rendements de deux actifs avec une vraie covariance connue

On compare la covariance empirique Ledoit Wolf et la troncature spectrale inspirée de l article 3

Le seuil de troncature est choisi de manière simple à partir des données et ne correspond pas encore au calibrage théorique de l article

On calcule aussi les poids d un portefeuille minimum variance avec deux actifs sans vente à découvert

On regarde l erreur de la matrice et la variance vraie du portefeuille calculée avec la covariance connue

Ce n est pas encore un backtest sur données réelles

## Lancer les expériences

```bash
pip install -r requirements.txt
python experiences/01_moyenne_dimension_1.py
python experiences/02_variance_dimension_1.py
python experiences/03_covariance_dimension_2.py
python -m unittest discover -s tests
```

Les graphiques sont enregistrés dans le dossier resultats

## Ce qu on retient pour l instant

Sur la normale les estimateurs classiques peuvent faire mieux

Sur Student t3 on voit bien que les observations extrêmes changent les résultats

La troncature peut réduire la sensibilité des poids mais elle peut aussi introduire du biais dans la covariance

On doit donc regarder plusieurs métriques et plusieurs simulations

## La suite

Faire varier le nombre d observations les distributions et les seuils

Vérifier expérimentalement les bornes de concentration quand les hypothèses sont respectées

Passer à plus d actifs puis à des données financières et aux changements de régime de volatilité

On gardera les mêmes contraintes de portefeuille pour toutes les méthodes

Le plan plus détaillé est dans [PLAN_IMPLEMENTATION.md](PLAN_IMPLEMENTATION.md)
