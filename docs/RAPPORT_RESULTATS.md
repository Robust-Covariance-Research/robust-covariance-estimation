# Premiers résultats sur la moyenne et la covariance

Enrique Jara Ron et Thomas Degardin

## Protocole

Chaque scénario présenté ci-dessous comporte 500 répétitions avec la graine 2026. À chaque répétition, les estimateurs reçoivent le même échantillon. Les simulations comparent la normale, Student t5 et Student t3, avec la même moyenne et la même variance en dimension 1 et la même covariance cible en dimension 2. Les tableaux du terminal s’obtiennent avec `python main.py`. [Tableaux et graphiques](../notebooks/demonstration.ipynb)

## Moyenne et variance en dimension 1

À 100 observations, chaque cellule donne la RMSE puis le quantile à 95 % de l’erreur absolue. Plus ces chiffres sont petits, plus les estimations sont proches de la vraie moyenne.

| Loi | Moyenne empirique | Median-of-Means | Catoni |
| --- | ---: | ---: | ---: |
| Normale | 0,0932 / 0,1709 | 0,1108 / 0,2179 | 0,0933 / 0,1698 |
| Student t5 | 0,1008 / 0,1949 | 0,1118 / 0,2168 | 0,0992 / 0,1939 |
| Student t3 | 0,0975 / 0,1864 | 0,1025 / 0,1977 | 0,0892 / 0,1705 |

Sur le graphique des quantiles, les courbes de Catoni et de la moyenne empirique se superposent presque sous la normale. Sous Student t3, le quantile à 95 % passe de 0,1864 à 0,1705 avec Catoni. À 500 observations, l’écart se réduit à 0,0888 contre 0,0851. Catoni utilise la variance connue et Median-of-Means utilise dix blocs.

Pour la variance à 200 observations, la médiane des variances par blocs fait passer le quantile à 95 % de 0,680 à 0,514 sous Student t3. Sous la normale, il passe de 0,211 à 0,247. Le quatrième moment infini de Student t3 en fait un scénario exploratoire pour la variance et la covariance.

## Covariance et portefeuille à deux actifs

Pour Student t3 à 150 observations, les deux premières colonnes numériques donnent la moyenne des normes de l’écart à la matrice cible. La dernière donne la variance moyenne des portefeuilles évalués sous la vraie covariance.

| Estimateur | Frobenius | Opérateur | Variance du portefeuille |
| --- | ---: | ---: | ---: |
| Empirique | 0,8163 | 0,7892 | 0,9126 |
| Ledoit–Wolf | 0,7960 | 0,7302 | 0,8979 |
| Troncature spectrale | 1,1166 | 1,0830 | 0,8866 |

Le graphique montre que sous Student t3, la troncature a la plus grande erreur matricielle et le plus faible surcroît de variance par rapport au portefeuille optimal de variance 0,8769. Le surcroît vaut 1,10 % avec la troncature et 4,07 % avec la covariance empirique. Sous la normale, les trois surcroîts restent entre 0,64 % et 0,67 %. Le classement dépend donc du critère et du scénario. La troncature utilise ici un seuil heuristique. [Questions à creuser](QUESTIONS_A_CREUSER.md)
