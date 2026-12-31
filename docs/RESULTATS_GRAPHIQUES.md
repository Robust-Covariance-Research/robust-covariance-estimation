# Nos premiers graphiques

Projet de recherche Enrique - Thomas

On part d'abord de la moyenne et de la variance en dimension 1. Ensuite on passe à la covariance en dimension 2 et à un premier portefeuille minimum-variance.

Les résultats viennent de **500 simulations avec la graine 2026**. On utilise 100 observations pour la moyenne, 200 pour la variance et 150 pour la covariance. Les méthodes sont comparées sur les mêmes tirages dans chaque scénario.

## 1. La moyenne en dimension 1

![RMSE de la moyenne](figures/01_moyenne_rmse.svg)

Sur la normale, la moyenne classique et Catoni donnent presque le même résultat. Median-of-Means est un peu moins précis en RMSE ici.

Sur Student t3, Catoni fait mieux que la moyenne classique dans cette simulation. Cela reste une première comparaison, et pas une conclusion générale.

## 2. Les erreurs les plus élevées

![Quantile 95 pour la moyenne](figures/02_moyenne_q95.svg)

On regarde maintenant le quantile à 95 % de l'erreur absolue. C'est plus intéressant que de regarder uniquement l'erreur moyenne quand on veut étudier les grandes déviations.

Sous Student t3, Catoni passe de 0,186 pour la moyenne classique à 0,171. Median-of-Means ne fait pas mieux ici avec dix blocs. On pourra faire varier ce paramètre.

## 3. La variance en dimension 1

![RMSE sur la variance](figures/03_variance_rmse.svg)

Sur Student t3, la variance classique devient beaucoup moins stable. Sa RMSE vaut environ 0,742 contre 0,336 pour la médiane des variances par blocs.

C'est un premier exemple qui montre pourquoi les données à queues lourdes posent problème. Attention, Student t3 a un quatrième moment infini. Les théorèmes qui supposent ce moment fini ne s'appliquent donc pas à ce cas.

## 4. La covariance en dimension 2

![Erreur de covariance en Frobenius](figures/04_covariance_frobenius.svg)

On compare la covariance empirique, Ledoit-Wolf et une troncature spectrale inspirée de l'article 3.

Avec notre premier choix de seuil, la troncature a une erreur de Frobenius plus élevée. Elle semble donc trop réduire certaines contributions. Il faudra tester plusieurs seuils avant de conclure.

## 5. Le risque du portefeuille

![Variance vraie du portefeuille](figures/05_portefeuille_risque.svg)

Cette fois, on regarde ce que les matrices estimées changent pour un portefeuille à deux actifs. Les poids sont positifs et leur somme vaut 1.

Sous Student t3, la troncature donne une variance vraie moyenne de 0,887 contre 0,913 avec la covariance empirique. Pourtant son erreur de covariance est plus élevée. C'est un premier exemple du fait qu'une meilleure matrice en norme ne donne pas toujours le meilleur portefeuille.

La variance minimale théorique, si on connaissait directement la vraie covariance, vaut environ 0,877. **Ce sont des résultats sur données simulées, pas un backtest réel**.

## 6. La stabilité des poids

![Stabilité des poids du portefeuille](figures/06_stabilite_poids.svg)

On regarde l'écart-type du poids du premier actif entre les simulations. Plus il est petit, moins le poids change quand on refait l'échantillon.

Sous Student t3, il est d'environ 0,165 pour la covariance empirique et 0,064 pour la troncature. La troncature donne donc des poids plus stables dans ce scénario. Ce n'est pas encore du turnover calculé sur plusieurs dates.

## Ce qu'on retient

On voit que le classement change selon la métrique. La troncature peut être moins précise en erreur de Frobenius mais plus stable pour les poids du portefeuille.

La suite logique est de faire varier le seuil de troncature et la corrélation entre les deux actifs. Ensuite on pourra passer à plus d'actifs puis à plusieurs régimes de volatilité.

Pour refaire les six graphiques et les exporter en PNG ou SVG :

```bash
pip install -r requirements-notebook.txt
python scripts/generer_graphiques.py
```
