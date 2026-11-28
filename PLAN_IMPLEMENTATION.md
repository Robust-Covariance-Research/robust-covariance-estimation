# Plan d'implémentation

On avance progressivement, avec des choses simples qu'on comprend et qu'on peut expliquer à Sirine.

| Étape | Ce qu'on fait | Ce qu'on regarde |
|---|---|---|
| 1. Moyenne en dimension 1 | Normale, moyenne empirique, Median-of-Means | RMSE, quantiles d'erreur |
| 2. Explorer | Student t3/t5, tailles d'échantillon, nombre de blocs, Catoni | Situations où la robustesse aide ou non |
| 3. Théorie | Simulations des probabilités de dépassement | Bornes sub-gaussiennes et rôle de la kurtosis |
| 4. Variance et matrices | Covariance empirique, normes, valeurs propres | Précision et stabilité |
| 5. Méthodes robustes | Ledoit-Wolf, troncature des articles 3 et 4 | Seuils, coût, biais, matrices PSD |
| 6. C++ | Refaire les opérations de base et comparer à NumPy | Tests puis interface pybind11 |
| 7. Finance | Portefeuille minimum-variance avec contraintes identiques | Risque réel et poids |
| 8. Données réelles | Fenêtres glissantes, validations chronologiques | Volatilité, turnover, frais, régimes |

## Lien avec les cinq articles

- Article 1 (Lugosi & Mendelson) : Median-of-Means et concentration.
- Article 2 (Catoni) : M-estimation et grandes déviations.
- Article 3 (Ke et al.) : premières covariances robustes par troncature.
- Article 4 (Minsker & Wei) : covariance matricielle, moyenne inconnue, adaptation.
- Article 5 (Minsker) : méthodes robustes de moyenne matricielle.

## Nos règles

- On change peu de paramètres à la fois, pour comprendre ce qu'ils font.
- On refait les expériences avec une graine fixe.
- On teste plusieurs répétitions, pas une seule simulation.
- On sépare les résultats théoriques de ce qu'on observe dans le code.
- Sur les données financières, on ne doit pas utiliser le futur pour décider dans le passé.
- On garde les mêmes contraintes de portefeuille pour comparer les estimateurs.

## Premier objectif concret

Avoir un script qui marche, un tableau de résultats et un graphique. Ensuite tester Student t3, faire varier n et k, et commencer à regarder les bornes théoriques.
