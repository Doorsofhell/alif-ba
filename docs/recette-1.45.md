# Recette web 1.45

## Mesure de fluidité

Chromium local, 390 × 844, processeur ralenti 4×, fenêtre de 2,5 s par scène, animations normales. Avant : Ballons 6 images, Lettres qui tombent 7, Pêche 7 ; longues tâches respectivement 8, 10, 9. Masquer uniquement le parcours pendant les activités fait passer les lettres à 142 images. Après masquage commun et déplacements par transformation : Ballons 137, Lettres 148, Pêche 150 ; longues tâches 3, 1, 0. Une répétition ultérieure, pendant les autres contrôles, donne 143, 140 et 114 images : le nombre dépend aussi de la charge de la machine. Mesures indicatives et non garanties sur un téléphone physique ; exécution headless et démarrage des scènes inclus.

Cause isolée : rendu et animations du parcours toujours actifs sous les écrans de jeu. Le DOM du parcours, les profils et les scores ne sont pas supprimés. Rendu restauré au retour à l’accueil.

## Contrôles

- Ouverture des 37 activités à 360 × 640, 390 × 844, 844 × 390 et 1200 × 800.
- Rébus des 300 niveaux, son/image, calendriers, titres et pagination.
- Écrans de réussite réels des jeux classiques et étendus ; présentation, trois étoiles et boutons visibles.
- Train : mot correspondant à l’image après bonne réponse, audio de ce mot, attente avant le tour suivant, absence de cadre vert, trois difficultés.
- Personnage commun et tête du profil, poisson déposé dans le seau, ballons sans autre sprite, cartes de famille et onglet Histoires.
- Profils, réglages audio et ressources hors connexion préservés.

Pas de test matériel Android ni de nouvelle APK pour cette livraison web.
