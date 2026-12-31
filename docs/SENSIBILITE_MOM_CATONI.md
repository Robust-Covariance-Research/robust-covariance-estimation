# Sensibilité de MoM et Catoni

On reprend les deux estimateurs de moyenne du projet, mais cette fois on fait varier leurs paramètres sur les mêmes tirages.

- 300 répétitions, graine 2026, n = 100 et 500.
- 3, 5, 10, 15 ou 25 blocs pour MoM.
- Pour Catoni, on multiplie le réglage initial par 0,25 ; 0,5 ; 1 ; 2 ou 4. Le réglage initial utilise toujours la variance propre connue (1) et delta = 0,05.
- En plus de la normale et des Student t5 et t3, on teste une normale avec un choc de +10 ajouté indépendamment à chaque observation avec une probabilité de 5 %.

La moyenne cible vaut 0 dans tous les cas (celle de la loi avant contamination). La moyenne de la loi contaminée vaut 0,5. Ce dernier cas teste donc la résistance à des observations qui déforment la cible, et non l'estimation de la moyenne de la loi contaminée.

## Résultats pour n = 100

RMSE et quantile à 95 % (Q95) de l'erreur absolue, pour quelques réglages :

| Loi | Classique RMSE / Q95 | MoM 10 blocs | MoM 25 blocs | Catoni facteur 1 | Catoni facteur 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Normale | 0,093 / 0,168 | 0,111 / 0,220 | 0,119 / 0,229 | 0,093 / 0,169 | 0,093 / 0,173 |
| Student t3 | 0,096 / 0,171 | 0,103 / 0,200 | 0,100 / 0,192 | 0,087 / 0,168 | 0,079 / 0,147 |
| Normale contaminée | 0,566 / 0,961 | 0,499 / 0,935 | 0,228 / 0,412 | 0,446 / 0,755 | 0,293 / 0,502 |

![Sensibilité des estimateurs](figures/07_sensibilite_mom_catoni.svg)

Sur la normale, la moyenne classique reste difficile à battre. Sous Student t3, augmenter le facteur de Catoni réduit les grandes erreurs dans cette expérience. Avec des chocs positifs, le choix du paramètre fait une grosse différence : MoM à 25 blocs est plus robuste que MoM à 10 blocs, surtout pour n = 100.

À n = 500, avec contamination, la RMSE est de 0,516 pour la moyenne classique, 0,466 pour MoM à 25 blocs et 0,339 pour Catoni avec le facteur 4. Garder un nombre de blocs fixe quand n augmente fait grossir les blocs : ils ont alors plus de chances de contenir des chocs.

## Limites et suite

Ce sont des résultats exploratoires. Les réglages sont comparés sur les mêmes simulations et ne sont pas validés hors échantillon. On ne peut pas conclure que 25 blocs ou un facteur 4 sont optimaux dans tous les cas. Il faudra voir comment choisir ces paramètres quand la variance est inconnue, et comment l'erreur se propage à la covariance et aux poids du portefeuille.

Les 88 résultats (biais, RMSE, Q95) sont dans le [CSV](sensibilite_mom_catoni.csv).

Pour refaire les calculs et le graphique depuis la racine :

```bash
python scripts/graphiques_sensibilite.py
python -m unittest discover -s tests
```
