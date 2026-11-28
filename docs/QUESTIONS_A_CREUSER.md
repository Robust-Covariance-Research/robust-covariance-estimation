# Questions à creuser

Enrique Jara Ron et Thomas Degardin

Les [premiers résultats](RAPPORT_RESULTATS.md) donnent deux expériences à faire en priorité.

1. Varier le nombre de blocs de MoM et le réglage de Catoni sur les mêmes tirages, pour comparer leur biais, leur RMSE et leur quantile d’erreur à 95 %.
2. Faire varier le seuil de troncature et la corrélation de la matrice cible, puis vérifier si l’écart entre le classement par erreur de covariance et le classement par risque du portefeuille persiste.

## Sur la moyenne et la variance

1. Pourquoi la moyenne classique peut-elle faire mieux que Median-of-Means sur une loi normale, même si MoM a une bonne borne de concentration ?
2. Est-ce que Catoni fait surtout une différence sur les erreurs extrêmes ou aussi sur la RMSE ?
3. Comment choisir le nombre de blocs de MoM sans perdre trop de précision ?
4. Les bornes théoriques sont-elles très conservatrices quand on les compare aux simulations ?
5. Pourquoi faut-il des moments d'ordre quatre pour contrôler correctement l'estimation de la variance ou de la covariance ?

## Sur la covariance et les portefeuilles

6. Comment choisir le seuil de troncature sans connaître la vraie covariance ?
7. Entre la norme de Frobenius et la norme spectrale, laquelle nous intéresse le plus pour mesurer le risque d'un portefeuille ?
8. Est-ce qu'une meilleure estimation de la covariance donne forcément des poids plus stables et un portefeuille moins risqué ?
9. Est-ce qu'une méthode robuste risque de réagir trop lentement à un vrai changement de volatilité ?
10. Comment choisir les paramètres sur les données financières sans utiliser des informations du futur ?

La suite sera de tester ces idées une par une, plutôt que de chercher à tout faire en même temps.
