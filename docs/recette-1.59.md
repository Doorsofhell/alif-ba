# Recette 1.59 — Phrases d’usage

## Contenu et ergonomie

Les 55 identifiants historiques sont conservés. Le contenu est isolé dans `data/phrases.json` : arabe vocalisé, traduction, situation, légende et lien de scène. Les accords féminins/masculins correspondent aux personnages illustrés ; Amir demeure un personnage fictif. Les dix étapes présentent d’abord les échanges, présentations, besoins et émotions, puis les habitudes et expressions de foi. Les expressions proches pouvant convenir à une même situation ne sont pas proposées comme réponses concurrentes.

55 nouvelles scènes sont regroupées dans quatre atlas WebP, conformément à la référence AB-ILLUSTRATIONS-2026-12-19-v1. Chaque vignette utilise une découpe SVG propre, même lorsque son emplacement est rectangulaire. Compression WebP qualité 88 et transparence conservée ; sources de génération distinctes. Les planches vides restantes ne sont jamais présentées.

Cartes et contexte s’organisent en colonne en portrait et côte à côte en paysage. Les phrases arabes disposent d’un interligne ample. Réécoute de 48 px minimum, traduction après réussite, titre stable et retour commun. L’étoile volante remplace ici le contour vert et les bulles passives du renard afin de laisser les cartes lisibles ; les contrôles interactifs du renard restent disponibles.

Les trois modes sont explicites : écouter et choisir une scène ; regarder/écouter une situation française et choisir la phrase arabe ; lire et choisir la scène. En mode situation, une réécoute avant le choix ne révèle pas l’arabe. Après réussite, la réécoute lit la phrase arabe. Le remplissage coloré utilise `readFill` et ses événements de début/fin réels ; les mouvements réduits conservent le texte sans effet de fond.

## Prononciation

Sept fichiers ajoutés : صباح الخير، مساء الخير، مع السلامة، شكرا، إن شاء الله، لا، ربما. Ils complètent مرحبا et نعم déjà enregistrés : neuf expressions sur 55. Collections Shtooka / Alis et voix Lingua Libre déjà intégrées ; crédits détaillés et licences dans `data/prononciations.json`, également embarqués hors connexion. Aucun changement de hauteur ni de vitesse. La finale grammaticale écrite est lue en pause. Le fichier explicitement prononcé par un locuteur cantonais et le verbe non vocalisé « انتظر » ont été écartés. Les 46 autres expressions conservent le lecteur de synthèse arabe.

## Contrôles

- Construction complète et 806 ressources précachées ; atlas et MP3 présents.
- `test_phrases159.py` : 55 textes/scènes × trois modes × trois formats (360 × 640, 390 × 844 et 844 × 390) ; cartes tactiles, débordements, textes longs, réponse correcte unique et trente cursus difficulté/niveau.
- Contrôles via les véritables boutons : traduction uniquement après réussite, réécoute française avant réponse en mode situation, lecture arabe après réussite, titre et mode mouvements réduits.
- Sept MP3 décodés dans Chromium (durées comprises entre 0,79 et 1,36 seconde). Début et fin de lecture pilotent le remplissage ; fond limité aux lettres.
- `test_quiz153.py`, sélection `xu` : neuf réponses, quatre bonnes/cinq erreurs, quatre étoiles pleines, cinq vides et temps conservé.
- Contrôle visuel des planches puis des captures de jeu en portrait/paysage, dont les réponses longues. Ces vérifications techniques ne constituent pas une écoute humaine exhaustive du corpus.
- Publication web 1.59 pour essai des visuels ; l’APK 1.58 existant reste une livraison distincte.
