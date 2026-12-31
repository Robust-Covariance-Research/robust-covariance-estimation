# Sensibilité de la troncature spectrale

On veut voir si le seuil qui donne la meilleure covariance est aussi celui qui donne le portefeuille le moins risqué.

## Protocole

On garde deux actifs de variances 1 et 1,5 et on fait varier leur corrélation (-0,5 ; 0,3 ; 0,8). Pour chaque scénario, on simule 250 échantillons de 100 observations avec la graine 2026. On compare la covariance empirique, Ledoit-Wolf et cinq multiplicateurs du seuil de troncature existant : 0,5 ; 1 ; 3 ; 6 ; 12. Le seuil est le multiplicateur fois la médiane des intensités des contributions par paires (la seule valeur propre potentiellement non nulle de chaque contribution, zéros compris). Il reste heuristique.

On utilise la normale, Student t5, Student t3 et une normale contaminée par des chocs symétriques de taille 8 sur le premier actif, avec 5 % de probabilité. Dans ce dernier cas, la cible est la covariance avant contamination. On calcule les poids long-only minimum-variance avec la covariance estimée, puis leur variance sous la vraie covariance cible.

## Résultats

Exemple avec une corrélation de 0,3 sous Student t3. Les erreurs matricielles sont relatives à la norme de la cible. Le surcroît de variance est relatif à la variance du portefeuille optimal construit avec la vraie covariance.

| Méthode | Frobenius | Spectrale | Surcroît de variance | Écart-type du poids 1 |
| --- | ---: | ---: | ---: | ---: |
| Empirique | 40,76 % | 42,54 % | 4,04 % | 0,133 |
| Ledoit-Wolf | 39,98 % | 41,37 % | 2,94 % | 0,062 |
| Troncature 3 | 53,77 % | 55,34 % | 1,36 % | 0,067 |
| Troncature 12 | 32,51 % | 33,64 % | 2,09 % | 0,095 |

![Comparaison du seuil et du risque](figures/08_sensibilite_troncature.svg)

Sous Student t3 à rho = 0,3, la troncature avec un facteur 12 donne la plus faible erreur de Frobenius, mais le facteur 3 donne le plus faible surcroît de variance. Avec contamination, le facteur 3 est meilleur en Frobenius et le facteur 0,5 en risque (surcroît de 5,23 %, contre 38,08 % pour la covariance empirique). Le meilleur choix en Frobenius diffère du meilleur choix en risque dans 11 des 12 scénarios simulés.

## Lien avec la norme opérateur

Pour des poids w et une covariance estimée S, on vérifie que

|wᵀ(S − Σ)w| ≤ ||S − Σ||₂ ||w||₂².

En effet, par Cauchy-Schwarz, |wᵀ(S − Σ)w| ≤ ||w||₂ ||(S − Σ)w||₂, et la définition de la norme opérateur donne le résultat. Cette borne est vérifiée à chaque simulation pour les 7 méthodes. Elle contrôle l'erreur sur la variance évaluée aux mêmes poids, pas directement le surcroît de variance par rapport à l'oracle. Pour un portefeuille long-only, ||w||₂² est aussi un indicateur de concentration.

## Limites et suite

Les gagnants sont calculés sur les simulations et ne sont pas un calibrage utilisable en pratique. Student t3 a un quatrième moment infini ; on ne peut pas appliquer sans précaution les garanties qui demandent ce moment. La stabilité des poids entre tirages n'est pas encore le turnover d'un backtest. On veut maintenant passer à plusieurs actifs et choisir les paramètres sans connaître la covariance cible.

Les 84 résultats agrégés sont dans le [CSV](sensibilite_troncature.csv). On y trouve aussi la norme induite 1, la variance vraie et la borne de risque.

Pour refaire l'expérience :

```bash
python scripts/graphiques_troncature.py
python -m unittest discover -s tests
```
