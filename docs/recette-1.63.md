# Recette 1.63 — La ville des lettres

## Écran et voyage

Le panneau mystère et le second mot-image ont été retirés à la demande de l’utilisateur. L’en-tête réunit titre, haut-parleur et neuf étoiles ; les bâtiments portent les mots arabes. Le personnage rejoint exactement l’extrémité du chemin. Le prochain chemin part du même point mondial, pendant que la caméra accompagne le déplacement. Les douze derniers segments sont conservés pour borner le rendu. Le point atteint, les segments et la dernière vue sont mémorisés dans une nouvelle clé `cityJourney.<profil>.<difficulté>`, sans modifier les clés de progression existantes.

Une réponse erronée garde le trajet réellement parcouru et passe à l’étape suivante selon la règle des neuf questions. Les bonnes destinations sont indiquées sur les bâtiments eux-mêmes. Le mot du lieu atteint peut être réécouté sans double lancement de la question ; la phrase de déplacement conserve le moteur audio existant.

## Lieux

52 images distinctes, 57 variantes de pancartes, 28 initiales. Atlas 23 : seize nouveaux lieux. Génération cartoon dans la charte, cellules remises dans un carré avec marges transparentes par ffmpeg pour préserver les proportions. Libellés arabes réels dessinés par le composant et non intégrés à l’image générée. Les commerces dont la pancarte ne représente pas un nom complet de lieu restent exclus des exemples simples de mots.

## Vérifications

- Construction et intégrité du précache.
- `test_city163.py` : 320×568, 360×640, 390×844, 667×375, 844×390, 1024×768 ; un à quatre choix intégralement visibles, sans chevauchement ni défilement ; neuf réponses, erreur comprise ; continuité géométrique après chaque étape, au niveau suivant et après rechargement ; séparation des difficultés ; réécoute et mouvement réduit.
- `test_places162.py` conserve les contrôles de banque et de réécoute partagés ; les anciens tests du panneau retiré sont remplacés par ceux de la ville continue.
- `test_quiz153.py` (mm), `test_audio_mystery156.py` (gm), `test_micro_ux161.py` : règles de scores et absence de régression des composants voisins.

## Suite proposée, non publiée

Trois principes à présenter : petites missions du quotidien (comprendre un besoin), adresses mystères (orientation spatiale), promenade à retenir (mémoire de séquences). Réutiliser lieux, personnage, chemins, voix et progression 3×10 ; tirage et dispositions propres à chaque jeu. Si plusieurs sont retenus, onglet « En ville » dans Jeux et ajout de chaque jeu au parcours, sans nouvelle entrée dans la barre principale.
