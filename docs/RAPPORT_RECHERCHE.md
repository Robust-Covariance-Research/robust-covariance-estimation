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

## 09 · Le rapport entre actifs et observations suffit-il ?

L'expérience 08 suggère qu'une forte réduction des covariances aide sous faible corrélation. Les 30 tirages par scénario et les deux contrôles à 20 actifs laissent une question ouverte. Que devient ce gain quand on dispose de davantage d'observations ?

On note $q=d/n$. À $q=0,1$, on dispose de dix observations par actif. À partir de $q=1$, la covariance empirique centrée est singulière car son rang ne dépasse pas $n-1$. Les contraintes de poids et la correction numérique de 08 permettent de continuer à comparer les allocations.

**Protocole.** Même modèle à cinq groupes que dans 08, corrélations 0,05 entre groupes et 0,30 dans chaque groupe. On fixe les réglages avant simulation. Pour chacune des deux lois (normale et t3) et des quatre dimensions, on génère 100 échantillons indépendants avec la graine 2028. On en conserve les $n$ premières lignes pour chaque taille et on donne les mêmes lignes à chaque méthode. Les cinq rapports visés sont 0,1, 0,25, 0,5, 1 et 2. Pour 25 actifs, le dernier rapport vaut 25/12, soit environ 2,08. Le CSV donne les rapports effectifs.

![À rapport fixe, la troncature seule progresse avec la dimension. À 100 actifs, la réduction des covariances aide surtout sur les fenêtres courtes.](figures/09_ratio_dimension.svg)

Les deux graphiques utilisent des échelles verticales différentes. Les abscisses sont des catégories. Chaque valeur mesure le surcroît moyen de variance $R$ par rapport au portefeuille oracle. Un chiffre faible est préférable.

### A · Même rapport de 0,1 sous Student t3

| Actifs | Observations | Empirique | Ledoit-Wolf | T1 | T1 avec réduction de 75 % | Équipondéré |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 100 | 20,58 % | 31,17 % | 10,01 % | **7,05 %** | 54,29 % |
| 25 | 250 | 17,14 % | 34,16 % | **8,33 %** | 13,86 % | 66,96 % |
| 50 | 500 | 16,49 % | 33,62 % | **6,33 %** | 18,53 % | 85,93 % |
| 100 | 1 000 | 12,61 % | 22,95 % | **3,97 %** | 17,34 % | 108,96 % |

Le rapport seul ne suffit pas à choisir entre les deux troncatures. À rapport constant, la taille des groupes et la répartition des volatilités changent aussi. L'équipondération donne le même poids aux actifs très volatils et aux actifs peu volatils. Son coût élevé dépend de cette construction.

### B · Même dimension de 100 actifs sous Student t3

Pour chaque tirage, on soustrait le surcroît de T1 à celui de T1 avec réduction de 75 %. Un écart négatif favorise la réduction. L'intervalle à 95 % est la moyenne des écarts plus ou moins 1,96 fois leur écart-type empirique divisé par $\sqrt{100}$. Il décrit l'incertitude Monte-Carlo de chaque comparaison prise séparément.

| Observations | Rapport | T1 | T1 avec réduction | Écart en points | Intervalle en points |
|---:|---:|---:|---:|---:|---:|
| 1 000 | 0,10 | 3,97 % | 17,34 % | +13,37 | +13,13 à +13,61 |
| 400 | 0,25 | 10,50 % | 19,98 % | +9,49 | +9,06 à +9,91 |
| 200 | 0,50 | 22,21 % | 23,50 % | +1,29 | +0,44 à +2,15 |
| 100 | 1,00 | 43,74 % | 29,28 % | −14,46 | −16,31 à −12,61 |
| 50 | 2,00 | 82,61 % | 37,64 % | −44,97 | −49,28 à −40,65 |

Les écarts sont calculés avant arrondi. Sous la normale, à 100 actifs, le signe change aussi entre 200 observations (+4,43 points) et 100 observations (−9,06 points). Une hypothèse est que la réduction limite le bruit quand les observations sont rares, mais efface des dépendances utiles quand elles sont abondantes. Cette grille ne permet pas de fixer un seuil universel.

### C · Peut-on corriger la variance sans toucher aux poids ?

On multiplie T1 par la trace vraie divisée par sa trace estimée. La trace est la somme des variances individuelles. Ce témoin utilise une information disponible uniquement en simulation.

| Student t3, 100 actifs | Biais T1 | Biais après correction | Surcroît commun |
|---|---:|---:|---:|
| 1 000 observations | −63,78 % | −12,52 % | 3,97 % |
| 50 observations | −91,97 % | −80,89 % | 82,61 % |

À 50 observations, même connaître la somme exacte des variances laisse un biais important. Il faudra étudier les dépendances et l'effet du choix des poids sur les mêmes données. Sur les 40 scénarios, le surcroît moyen change de moins de 0,00001 point après correction. Les écarts numériques les plus grands apparaissent sur des matrices singulières.

**Contrôles numériques.** On calcule les poids de paires dans une matrice de taille $n\times n$. Son laplacien $L$ contient les sommes de poids sur la diagonale et les poids opposés ailleurs. La troncature vaut $X^\top L X/[n(n-1)]$. À 1 000 observations et 100 actifs, le pic tracé pour cette fonction est de 23,66 Mio sur la machine de test, contre 381 Mio théoriques pour les seuls vecteurs de différences. Cette mesure exclut la mémoire du reste du processus. Un cas à 10 actifs et 5 observations faisait cycler le solveur de 08. En cas de cycle, on avance désormais jusqu'au premier poids nul avant de retirer un actif. Un test rejoue le tirage.

[Code de 09](../experiences/09_ratio_dimension.py) · [240 résultats](09_ratio_dimension.csv) · [Tests](../tests/test_ratio_dimension.py). Les intervalles du CSV sont en unités décimales, avec l'empirique puis T1 comme références. L'équipondération ne prévoit aucune variance, sa colonne de biais reste vide.

## Décision pour la suite

**10 · Structures de dépendance.** Garder 100 actifs et comparer 100 et 200 observations de part et d'autre du changement de classement. Faire varier la corrélation entre groupes à volatilités fixées, puis comparer aux témoins diagonal et à corrélation uniforme. Vérifier si le gain de la réduction dépend des groupes eux-mêmes.

En fin de série, reprendre les expériences les plus instructives dans des notebooks. Alterner question, formule, cellule de calcul, graphique et interprétation, en réutilisant les modules testés.

Les étapes suivantes porteront sur les structures de dépendance, les chocs, les méthodes alternatives, la calibration sur données passées et les changements de régime avant le portefeuille multi-allocatif. Pour chaque étape, consigner la question, le témoin, les paramètres, les résultats, les limites et la décision suivante.

## Reproduction depuis la racine

Après installation de requirements.txt, exécuter les commandes suivantes. Les deux scripts graphiques nécessitent aussi requirements-notebook.txt. Les exports remplacent les tableaux correspondants.

~~~sh
python main.py
python -m experiences.05_borne_mom
python scripts/graphiques_sensibilite.py
python scripts/graphiques_troncature.py
python -m experiences.08_multi_actifs
python -m experiences.09_ratio_dimension
python scripts/graphique_ratio.py
python -m unittest discover -s tests
~~~
