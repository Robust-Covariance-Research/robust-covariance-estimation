# Plan d'implémentation

Enrique Jara Ron et Thomas Degardin

On part des bases et on ajoute les difficultés petit à petit. Le but est de comprendre les calculs, puis d'explorer plusieurs situations avant de passer aux données réelles.

## 1. Commencer en dimension 1

On simule une loi normale, puis des Student t5 et t3. On compare la moyenne classique, Median-of-Means et Catoni.

On regarde la RMSE, les quantiles d'erreur et l'effet du nombre de blocs. On étudie ensuite la variance et le rôle de la kurtosis.

On essaye aussi de retrouver expérimentalement la borne de Median-of-Means. On fait attention à distinguer une borne théorique et ce qu'on observe sur les simulations.

## 2. Passer à la covariance en dimension 2

On simule deux actifs avec une covariance connue. On compare la covariance empirique, Ledoit-Wolf et la troncature spectrale de l'article 3, avec un premier réglage simple.

On regarde les erreurs de Frobenius et spectrale, les valeurs propres, la stabilité des poids et le risque d'un portefeuille minimum-variance.

## 3. Explorer les paramètres

On fait varier le nombre d'observations, les corrélations, les distributions et les seuils de troncature. On répète les simulations pour ne pas conclure à partir d'un seul tirage.

On pourra ensuite comparer des méthodes adaptatives et vérifier les hypothèses de moments des théorèmes.

## 4. Aller vers plus d'actifs

On garde les mêmes données et contraintes pour comparer les estimateurs. On étudie les poids de portefeuille et la différence entre risque estimé et risque réel sur des simulations contrôlées.

## 5. Ajouter des données financières

On utilisera des fenêtres glissantes et une validation chronologique pour ne pas regarder dans le futur. On testera différents régimes de volatilité, puis le turnover et les coûts.

### Portefeuilles à comparer après les simulations

| Portefeuille candidat | Question à tester |
|---|---|
| Cryptoactifs susceptibles d’évoluer ensemble | Le risque est-il davantage sous-estimé lorsque les corrélations augmentent pendant les baisses ? |
| Actions d’une même filière, avec des paniers séparés pour les semi-conducteurs, les processeurs, le lithium et les batteries | La réduction des covariances efface-t-elle une dépendance sectorielle utile ? |
| Actions de secteurs différents, par exemple Ford, Coca-Cola et NVIDIA | Les corrélations sont-elles effectivement faibles et le restent-elles hors échantillon ? |
| Portefeuille mixte associant actions, obligations, or et cryptoactifs | Quelle méthode conserve une allocation stable quand les dépendances entre classes changent ? |

**Test inspiré de l’expérience 10.** À chaque date de rééquilibrage, chercher sur la seule fenêtre passée deux paniers de même taille et de corrélation moyenne proche. L’un présente des groupes marqués, l’autre des corrélations plus homogènes. Comparer ensuite, sur la période suivante, l’effet d’une même réduction des covariances sur la variance réalisée et l’erreur de prévision. Répéter avec plusieurs compositions pour vérifier que le résultat ne dépend pas de quelques titres.

Mesurer les corrélations sur les rendements de chaque fenêtre. Pour les paniers mixtes, aligner la devise, les horaires de clôture et les intervalles de rendement, y compris les week-ends crypto. Comparer les estimateurs à l’équipondération avec les mêmes contraintes et dates de rééquilibrage.

## 6. Consolider la partie numérique

On comparera les opérations matricielles NumPy avec une implémentation simple en C++. Puis on reliera les deux avec pybind11 et des tests.

## Feuille de route des expériences 11 à 22

La répartition ci-dessous est une proposition à confirmer ensemble. Les expériences 11, 13 et 18 peuvent commencer en parallèle à partir de la version commune qui contient les expériences 01 à 10.

| Étape | Question ou livrable | Pilotage proposé |
|---|---|---|
| 11 · Contamination | Distinguer erreurs de mesure et risque réel dans les [deux scénarios de reprise](BILAN_2026-12-31.md#reprise-proposée--expérience-11). | Thomas |
| 12 · Troncature et réduction | Croiser les deux paramètres et valider les configurations retenues sur de nouveaux tirages. | Thomas |
| 13 · Estimateurs | Comparer OAS, Tyler régularisé, Huber et les références existantes sous les mêmes contraintes. | Enrique |
| 14 · Calibration adaptative | Sélectionner les paramètres à partir des seules données disponibles lors de la décision. | Ensemble |
| 15 · Changements de régime | Mesurer le délai de réaction aux chocs persistants et aux ruptures de corrélation. | Thomas |
| 16 · Allocation | Comparer équipondération, minimum de variance, parité de risque et contraintes par classe. | Ensemble |
| 17 · Données réelles | Tester les paniers de la section 5 avec fenêtres glissantes, rotation et coûts. | Ensemble |
| 18 · Analyse spectrale | Comparer rang effectif, concentration des valeurs propres et dimension nominale. Alimenter la calibration de 14. | Enrique |
| 19 · Généralisation | Tester la stabilité sur d’autres marchés et périodes réservées à l’évaluation. | À répartir |
| 20 · Calcul numérique | Comparer temps, mémoire et précision de NumPy et C++ avant de monter en dimension. | À répartir |
| 21 · Notebooks | Rendre les expériences décisives reproductibles avec formules, graphiques et interprétation. | À répartir |
| 22 · Rapport final | Documenter les résultats, contre-exemples, limites et pistes ouvertes. | Ensemble |

### Travailler à deux

| Branche proposée | Travail |
|---|---|
| `recherche/11-contamination` | Queues lourdes et chocs |
| `recherche/12-calibration` | Grille conjointe de paramètres |
| `recherche/13-estimateurs` | Estimateurs alternatifs |
| `recherche/15-regimes` | Scénarios temporels |
| `recherche/18-analyse-spectrale` | Diagnostics spectraux |

Après fusion des expériences 06 à 10, partir de la dernière version de `origin/main`. Par exemple, pour démarrer la 13 dans un clone où la branche n’existe pas encore, lancer `git fetch origin` puis `git switch -c recherche/13-estimateurs origin/main --no-track`. Si la branche existe déjà en local, utiliser `git switch recherche/13-estimateurs` puis `git merge --ff-only origin/main` avant les premiers changements si l’historique le permet.

Pour limiter les conflits, chaque expérience peut conserver son script dans `experiences/`, ses tests dans `tests/`, ses tableaux dans `docs/` et ses graphiques dans `docs/figures/`. Préfixer les nouveaux exports par le numéro de l’expérience. Documenter les hypothèses, les graines, le témoin et les limites dans une note dédiée, puis ajouter un lien depuis le rapport commun. Ouvrir une PR par sujet avec le résultat des tests.

## Lien avec les articles

Les articles 1 et 2 donnent les bases sur Median-of-Means et Catoni. L'article 3 sert de point de départ pour la covariance robuste.

Les articles 4 et 5 permettent d'aller plus loin vers les estimateurs matriciels et les méthodes adaptatives.

On gardera toujours les limites en tête. Les garanties en données i.i.d. ne s'appliquent pas automatiquement à des rendements financiers avec des changements de régime.

Voir aussi [nos questions à creuser](QUESTIONS_A_CREUSER.md).
