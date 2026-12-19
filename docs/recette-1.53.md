# Recette web 1.53

## Notation selon l’activité

| Activité | Règle retenue |
| --- | --- |
| Écoute et touche, Ballons de syllabes, Arrose la lettre, Lettres qui tombent, Voyelle magique en défi, Maison des lettres, Chasse aux points, Vrai ou faux, Sons longs | Neuf questions maximum ; bonne réponse = étoile pleine, erreur = étoile vide, passage à la question suivante ; temps de réponse et record par profil et niveau. |
| Pêche, Train des formes, Course, Chiffres, Corps humain, Couleurs, Jours, Mois, Famille, Phrases | Même notation pour les questions à choix unique. Les séquences du corps humain et les séquences de deux couleurs ou membres de famille gardent leurs étapes et leur notation de réalisation. |
| Labyrinthe alphabet | Un labyrinthe complet, cinq à neuf lettres selon la difficulté ; déplacement libre par passages voisins, impasses et retour autorisés ; trois étoiles sans détour, deux si les pas supplémentaires ne dépassent pas la longueur du chemin direct, une pour un parcours terminé au-delà ; nombre de pas et temps affichés. Aucun vide/plein par déplacement. |
| Memory, Loto, Tracé | Règles existantes conservées : paires et essais, grille complétée, couverture/précision du tracé. Pas de neuf réponses artificielles. |
| Construis le mot, Mot mystère, Mots croisés, Chanson de l’alphabet | Objectifs complets et actions intermédiaires conservés ; notation globale de réalisation/précision. |
| Histoires et comptines | Texte et mots à retrouver conservés ; note globale selon les mots réussis du premier coup. |
| Voyelles libres, découverte et lecture accompagnée | Exploration ou séquences pédagogiques courtes ; pas de pénalisation ajoutée. |

Les clés historiques des niveaux et des progressions sont conservées. Les quiz utilisent le composant commun de score plutôt que des copies par jeu. La durée porte sur le temps de réponse, pause lorsque la page est masquée ; les retours pédagogiques ne sont pas inclus. Le labyrinthe affiche sa durée totale sans limite de temps.

## Labyrinthe

Génération d’un arbre couvrant par parcours en profondeur, avec entrée en haut à gauche et sortie en bas à droite. Chaque paire de cases voisines dispose d’un passage ou d’un mur, partagé visuellement par les deux cases. Toutes les cases sont atteignables. Les lettres sont réparties sur le chemin reliant l’entrée à la sortie et collectées dans l’ordre ; les couloirs restent praticables dans les deux sens. La difficulté modifie la taille (5×5, 6×6, 7×7) et le nombre de lettres (5, 7, 9).

## Ballons

Six trajectoires indépendantes restent dans la zone de jeu, rebondissent sur ses limites et se déplacent horizontalement et verticalement. Le mauvais ballon perd progressivement son volume et descend en ondulant ; il ne déclenche ni éclatement ni particules. Le bon ballon conserve le retour de réussite. Le mode mouvements réduits garde les cibles stables et réduit l’animation de dégonflage.

## Contrôles

- `python3 tools/build.py`
- `CHROMIUM_PATH=... python3 tools/test_quiz153.py` : sélections réelles dans les dix-neuf familles de quiz, résultat mixte de quatre bonnes réponses et cinq erreurs, étoiles et temps ; exceptions ; traversée et retour arrière dans le labyrinthe ; trajectoires et dégonflage.
- `CHROMIUM_PATH=... python3 tools/test_layout153.py` : étoiles sur une ligne et labyrinthe dans l’écran à 360×640, 390×844 et 844×390.
- `CHROMIUM_PATH=... UX_PART=interaction python3 tools/test_game_ux145.py` : interactions existantes, train et lecture, personnages, pêche, famille et histoires.

Aucun APK produit dans cette livraison web.
