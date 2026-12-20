# Recette 1.69 — Sentier naturel et pavés arrondis

Choix utilisateur appliqués : proposition 1 pour La ville des lettres ; proposition 2 pour Où aller ?. Le module `AlifPlaces.surface` dessine uniquement la finition ; il ne modifie ni `stage.paths`, ni les points d’arrivée, ni les données de voyage. Les pavés sont arrondis, espacés et orientés selon la tangente du chemin. La jonction possède une pierre centrale et exclut les pierres proches pour éviter les superpositions. Les trois couches du sentier naturel suivent les mêmes trajectoires ; les pointillés anciens sont retirés.

Les deux styles ont une palette claire et sombre. Les décors restent sans interaction ni animation supplémentaire. Les bâtiments sont visibles dès la question ; leurs choix s’activent toujours après la voix.

Validation : build, syntaxe du module et diff ; `test_city_display168.py` vérifie aussi le style par jeu, la jonction unique, les pavés et les trajectoires séparées sur quatre formats, sans défilement ni nouvelles requêtes d’atlas. Rendu local sur deux frames : 15 à 33 ms lors du contrôle. `test_city163.py` passe sur six formats, trois/quatre choix, neuf déplacements, passage de niveau et rechargement, réécoute, sauvegarde, caméra et mouvement réduit. Publication web uniquement, sans changement de scores.
