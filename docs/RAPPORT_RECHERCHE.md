# De la moyenne robuste à l'allocation multi-actifs

**Question directrice.** Quand une covariance plus précise donne-t-elle un portefeuille moins risqué ? Nous distinguons trois objectifs dès le départ. Estimer la matrice, choisir les poids et prévoir la variance de ces poids.

Nous simulons des données dont nous connaissons la cible. Chaque méthode reçoit les mêmes observations à chaque répétition. Les écarts mesurent donc les différences de méthode sur les mêmes tirages. Les numéros suivent les scripts du dépôt.

## 01 à 05 · Pourquoi limiter le poids des extrêmes ?

| Expérience | Idée mathématique | Observation et nouvelle question |
|---|---|---|
| 01 · Moyenne | Median-of-Means (MoM) prend la médiane des moyennes de $k$ blocs. Quelques blocs extrêmes ont ainsi moins d'influence. | Sous la normale à $n=100$, l'erreur quadratique moyenne sous racine (RMSE) monte de 0,0932 à 0,1108 avec 10 blocs. Que coûte cette protection ? |
| 02 · Variance | Les écarts à la moyenne sont élevés au carré. On teste la médiane des variances de 10 blocs. | À $n=200$ sous Student t3, le seuil sous lequel tombent 95 % des erreurs absolues passe de 0,680 à 0,514. Sous la normale il monte de 0,211 à 0,247. |
| 03 · Deux actifs | La variance de poids $w$ vaut $w^\top\Sigma w$. On minimise cette quantité avec la matrice estimée, puis on évalue les poids avec la vraie matrice. | Sous t3 à $n=150$, la troncature dégrade l'erreur de Frobenius (1,1166 contre 0,8163 pour l'empirique) et réduit la variance (0,8866 contre 0,9126). D'où vient cet écart ? |
| 04 · Catoni | On cherche par dichotomie la moyenne $\theta$ qui annule $\sum_i\psi(\alpha(x_i-\theta))$. Le score croît lentement pour les grands écarts. | Sous t3 à $n=100$, la RMSE passe de 0,0975 à 0,0892. Le gain dépend-il de $\alpha$ ? |
| 05 · Borne MoM | Pour une variance unitaire, le rayon testé vaut $2/\sqrt m$ avec $m$ observations par bloc. La probabilité de dépassement est majorée par $\exp(-k/8)$. | Sous t5 avec 24 blocs de 25, aucun dépassement de 0,4 en 1 000 essais pour une borne proche de 5 %. Une borne peut être prudente. Zéro dépassement observé ne prouve pas une probabilité nulle. |

[Résultats initiaux](RAPPORT_RESULTATS.md) et [six graphiques](RESULTATS_GRAPHIQUES.md). Les comparaisons 01 à 04 reprennent les tableaux à 500 répétitions. La Student t3 a une variance finie et un quatrième moment infini, ce qui limite les garanties disponibles pour les carrés.

## 06 · Combien de blocs et quelle intensité pour Catoni ?

L'étude de sensibilité compare cinq nombres de blocs et cinq multiplicateurs de $\alpha_0=\sqrt{2\log(40)/n}$, avec variance propre connue égale à 1. La cible reste zéro même quand 5 % des observations reçoivent un choc de +10. La moyenne de la loi contaminée vaut alors 0,5.

| RMSE sur 300 tirages | Classique | MoM 25 | Catoni ×4 |
|---|---:|---:|---:|
| Normale, 100 | 0,093 | 0,119 | 0,093 |
| Student t3, 100 | 0,096 | 0,100 | 0,079 |
| Chocs, 100 | 0,566 | 0,228 | 0,293 |
| Chocs, 500 | 0,516 | 0,466 | 0,339 |

**Pourquoi plus de données peuvent-elles dégrader MoM ?** À 25 blocs, leur taille passe de 4 à 20. La probabilité qu'un bloc contienne au moins un choc vaut $1-0,95^m$. Elle passe de 18,5 % à 64,2 %. La médiane peut alors porter sur un bloc touché. Une piste consiste à fixer la taille des blocs et à faire varier leur nombre avec $n$.

[Protocole, figure et 88 résultats](SENSIBILITE_MOM_CATONI.md).

## 07 · Le seuil qui protège la matrice protège-t-il les poids ?

Pour chaque paire, on pose $z=x_i-x_j$ et $q=\|z\|^2/2$. La moyenne des matrices $zz^\top/2$ donne la covariance empirique. La troncature multiplie chaque contribution par $\min(1,k\,\mathrm{médiane}(q)/q)$ pour $q>0$. Elle plafonne ainsi les paires extrêmes. Ledoit-Wolf rapproche la matrice d'une identité mise à l'échelle.

Le portefeuille oracle connaît $\Sigma$. Il respecte les mêmes contraintes de poids positifs ou nuls et de somme 1. Le surcroît $R=w^\top\Sigma w/(w_*^\top\Sigma w_*)-1$ mesure le coût de l'estimation en variance. La norme de Frobenius additionne les carrés des erreurs de toutes les entrées avant de prendre la racine.

| Student t3, corrélation 0,3, 100 observations, 250 tirages | Frobenius relative | Surcroît $R$ |
|---|---:|---:|
| Empirique | 40,76 % | 4,04 % |
| Ledoit-Wolf | 39,98 % | 2,94 % |
| Troncature ×3 | 53,77 % | **1,36 %** |
| Troncature ×12 | **32,51 %** | 2,09 % |

Sur 12 scénarios, les minima des deux colonnes diffèrent 11 fois. Choisir le minimum de Frobenius coûte plus d'un point de $R$ dans 4 cas. Ce seuil descriptif aide à lire l'ampleur des écarts. Il ne constitue pas un test statistique. [Protocole et 84 résultats](SENSIBILITE_TRONCATURE.md).

## 08 · Les résultats persistent-ils au-delà de deux actifs ?

On remplace la formule à deux actifs par une optimisation sur le simplexe. Sur les actifs retenus, les poids sont proportionnels à $S^{-1}\mathbf 1$. On retire les poids négatifs et on réintroduit un actif exclu si sa contribution marginale peut diminuer la variance. On vérifie $w^\top S w-\min_i(Sw)_i$ proche de zéro. Une correction diagonale de $10^{-10}$ fois la variance moyenne stabilise la résolution quand $d\ge n$. Les mesures utilisent la matrice initiale.

**Protocole.** Les volatilités vont de 0,6 à 1,6. On répartit les actifs à tour de rôle dans cinq groupes. La corrélation vaut $\rho$ entre groupes et $\rho+0,25$ dans un groupe. À cinq actifs, chaque groupe contient un seul actif. Les Student utilisent un facteur aléatoire commun par observation pour conserver la covariance cible. Les chocs symétriques de huit écarts-types touchent le premier actif avec probabilité 5 %. La cible reste celle d'avant les chocs.

| Axe | Valeurs |
|---|---|
| Actifs et observations | 5, 10, 20, 50, 100 actifs et 60 ou 120 observations |
| Dépendance et lois | 0,05 ou 0,45 entre groupes, normale, t5, t3, normale avec chocs |
| Méthodes | Empirique, Ledoit-Wolf, cinq seuils (0,5, 1, 3, 6, 12) croisés avec quatre réductions (0, 25, 50, 75 %) |
| Exploration | 80 scénarios × 30 tirages × 22 méthodes, graine 2026 |
| Contrôle | 20 actifs, 60 observations, t3, 200 nouveaux tirages par corrélation, graine 2027 |

Dans les CSV, T1_diag0.75 désigne une troncature au seuil médian suivie de $S_a=(1-a)S+a\,\mathrm{diag}(S)$ avec $a=0,75$. Les variances restent intactes et les covariances sont divisées par quatre.

### Que change le nombre d'actifs ?

Sous t3 avec 60 observations et une corrélation entre groupes de 0,05, voici le surcroît de variance moyen. Les quatre méthodes sont fixées pour toutes les dimensions.

| Actifs | Empirique | Ledoit-Wolf | T1 | T1 avec réduction de 75 % |
|---:|---:|---:|---:|---:|
| 5 | 15,23 % | 29,12 % | 8,83 % | 3,99 % |
| 10 | 29,22 % | 35,51 % | 14,67 % | 7,95 % |
| 20 | 39,64 % | 47,51 % | 27,97 % | 14,30 % |
| 50 | 60,31 % | 66,14 % | 48,43 % | 27,22 % |
| 100 | 76,15 % | 79,64 % | 69,76 % | 35,27 % |

Le surcroît augmente pour les quatre méthodes. La taille des groupes change aussi, ce qui empêche d'attribuer toute la hausse au seul rapport dimension sur observations.

Sur l'ensemble des 80 scénarios, le meilleur réglage en Frobenius diffère du meilleur en variance dans 77 cas. L'écart de surcroît dépasse un point dans 49 cas. Cette fréquence dépend de la grille des 22 méthodes. Les meilleurs scores sont sélectionnés sur les mêmes simulations et peuvent être optimistes.

### Contrôle sur de nouveaux tirages

| Méthode | $R$ à 0,05 | $R$ à 0,45 | Biais relatif de variance à 0,05 | Biais à 0,45 |
|---|---:|---:|---:|---:|
| Empirique | 39,67 % | 18,07 % | −65,24 % | −41,97 % |
| Ledoit-Wolf | 47,10 % | 30,92 % | −50,63 % | −42,08 % |
| T1 sans réduction | 28,34 % | **9,42 %** | −77,24 % | −75,06 % |
| T1 avec réduction de 75 % | **15,25 %** | 31,95 % | −80,19 % | −89,31 % |

La réduction aide à faible corrélation et pénalise les poids à forte corrélation dans ces deux cas. Elle peut supprimer une information de dépendance utile. Le biais est la moyenne de $w^\top S w/(w^\top\Sigma w)-1$. À −80 %, la variance annoncée ne représente en moyenne que 20 % de la vraie variance à ces poids.

**Expérience témoin.** Remplaçons $\Sigma$ par $0,2\Sigma$. Tous les portefeuilles voient leur variance annoncée multipliée par 0,2. Leur classement reste identique. Les poids sont optimaux, le biais vaut −80 % et l'erreur relative de Frobenius vaut 80 %. Le test automatisé vérifie cette invariance. Ce mécanisme suffit à expliquer comment les critères peuvent diverger. Il reste à mesurer quelle part du biais observé provient de l'échelle.

[Grille complète](08_dimensions.csv) · [Contrôle](08_controle_t3.csv) · [Code](../experiences/08_multi_actifs.py) · [Tests](../tests/test_multi_actifs.py). Les ratios sont enregistrés en décimal. La concentration vaut $\sum w_i^2$. Le CSV donne aussi le quantile à 95 % et l'erreur type de la moyenne de $R$.

## Décision pour la suite

La grille explore des configurations choisies sur simulations. Les 30 tirages procurent une première indication et les 200 nouveaux tirages couvrent seulement deux cas. Aucun réglage universel ne se dégage. Il manque encore une validation chronologique, le turnover et les coûts pour juger une allocation réelle.

**09 · Isoler l'effet de $d/n$.** Fixer la structure des groupes et comparer plusieurs couples à rapport identique, puis faire varier $n$ à $d$ fixé. Ajouter deux témoins, l'équipondération et une covariance remise à l'échelle par la trace vraie uniquement comme diagnostic de simulation. Comparer les écarts de risque tirage par tirage avec leur incertitude. Mesurer la mémoire avant d'élargir la grille car les différences par paires occupent un espace proportionnel à $n^2d$.

Les étapes suivantes porteront sur les structures de dépendance, les chocs, les méthodes alternatives, la calibration sur données passées et les changements de régime avant le portefeuille multi-allocatif. Pour chaque étape, consigner la question, le témoin, les paramètres, les résultats, les limites et la décision suivante.

## Reproduction depuis la racine

Après installation de requirements.txt, exécuter les commandes suivantes. Les deux scripts graphiques nécessitent aussi requirements-notebook.txt. Les exports remplacent les tableaux correspondants.

~~~sh
python main.py
python -m experiences.05_borne_mom
python scripts/graphiques_sensibilite.py
python scripts/graphiques_troncature.py
python -m experiences.08_multi_actifs
python -m unittest discover -s tests
~~~
