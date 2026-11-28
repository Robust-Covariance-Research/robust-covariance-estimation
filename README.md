# Estimation robuste de la covariance

Projet de recherche avec Thomas

On commence par des expériences simples en dimension 1 pour comprendre les estimateurs. Ensuite, on passe à la covariance en dimension 2, puis à plusieurs actifs.

L'objectif est de voir dans quelles situations les méthodes robustes sont utiles. On veut aussi comprendre si une meilleure covariance permet vraiment de construire des portefeuilles moins risqués.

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

## Lancer le code

```bash
pip install -r requirements.txt
python experiences/01_moyenne_dimension_1.py
python experiences/02_variance_dimension_1.py
python experiences/03_covariance_dimension_2.py
python experiences/04_catoni_dimension_1.py
python experiences/05_borne_mom.py
python -m unittest discover -s tests
```

Les premiers scripts créent leurs graphiques dans le dossier `resultats`.

## Le lien avec l'optimisation de portefeuille

Pour un portefeuille de poids `w`, le risque dépend de la covariance selon `w.T @ Sigma @ w`.

On veut comprendre si une covariance moins sensible aux rendements extrêmes permet d'avoir des poids plus stables et une volatilité réalisée plus faible. Mais une meilleure estimation statistique ne garantit pas toujours un meilleur portefeuille.

Pour l'instant, on reste sur des simulations simples. Les données réelles, les changements de régime et les coûts de rebalancement viendront ensuite.

La suite est dans le [plan d'implémentation](PLAN_IMPLEMENTATION.md). On garde aussi nos [questions à creuser](QUESTIONS_A_CREUSER.md) au fur et à mesure.
