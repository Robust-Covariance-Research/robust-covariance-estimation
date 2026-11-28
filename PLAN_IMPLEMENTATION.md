# Plan d implémentation

Projet avec Thomas

On avance petit à petit en partant des bases et on essaye surtout de comprendre ce qu on obtient

## Étape 1  dimension 1

Moyenne classique puis Median of Means sur des données gaussiennes

On ajoute Student t5 puis Student t3 et on fait varier n et le nombre de blocs

On compare RMSE erreur moyenne et quantiles d erreur

On passe ensuite à la variance et on regarde le rôle de la kurtosis

## Étape 2  covariance en dimension 2

On construit une vraie matrice de covariance et on simule deux actifs corrélés

On compare covariance empirique Ledoit Wolf et troncature spectrale inspirée de Ke et al

On vérifie la symétrie les valeurs propres et les erreurs Frobenius et spectrale

On teste différents seuils sans présenter le réglage simple comme la méthode théorique adaptative

## Étape 3  explorer plus de situations

Changer la taille des échantillons le nombre d actifs les corrélations et les distributions

Répéter chaque simulation pour ne pas conclure sur un seul tirage

Regarder les erreurs les temps de calcul et la stabilité des estimations

Tester les bornes sub gaussiennes et les hypothèses sur les moments

Bien distinguer Student t5 qui a un quatrième moment fini de Student t3 qui n en a pas

## Étape 4  premiers portefeuilles

Commencer par deux actifs et un portefeuille minimum variance avec poids positifs

Puis augmenter la dimension et comparer les poids les risques et leur stabilité

Une bonne covariance ne donne pas forcément un meilleur portefeuille

## Étape 5  aller vers les données réelles

Utiliser des rendements financiers puis des fenêtres glissantes

Étudier plusieurs régimes de volatilité et les coûts de rebalancement

Calibrer les paramètres sur les données passées seulement avec validation chronologique

## Étape 6  partie numérique et suite des articles

Refaire les opérations matricielles de base en C++ les comparer à NumPy puis utiliser pybind11

Ajouter ensuite les méthodes adaptatives ou Huber seulement une fois la première comparaison comprise

Les articles 1 et 2 donnent les idées sur les moyennes robustes

L article 3 est notre point de départ pour les covariances robustes

Les articles 4 et 5 donnent des pistes pour aller plus loin sur les matrices

On garde le code simple et on teste chaque nouvelle étape
