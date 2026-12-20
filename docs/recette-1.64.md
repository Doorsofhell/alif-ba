# Recette 1.64 — Ville : choix, voix et paysage

## Règles définitives

Toujours trois ou quatre destinations distinctes, y compris les anciennes étapes 4/8 et les séquences du parcours. Les destinations sont cachées et inactives pendant la lecture de la lettre. Le callback optionnel ajouté à `play` est lié au jeton audio : arrêt, remplacement ou sortie empêchent une ancienne question de libérer une nouvelle étape. Les mots de lieux déjà montrés sont dépriorisés quand la banque autorise de nouveaux choix.

Les chemins comportent des courbes dans toutes les familles de lettres. Les points de contrôle restent dans la zone de jeu. Le point atteint, les derniers segments et la caméra restent ceux du voyage continu 1.63 ; aucune clé de score ou de niveau n’est modifiée.

## Décor

Le décor utilise le composant partagé `AlifPlaces` : collines, ciel, nuages, oiseaux, arbres, fleurs, banc et lampadaire. Les quatre accessoires cartoon propres sont dans `illustrations/decor-town.webp`, atlas 2×2. Les positions sont écartées des rectangles des bâtiments et du personnage ; les accessoires au sol restent dans la partie terrestre. Un décor côtier apparaît après le port, la plage ou le yacht. Les animations utilisent uniquement de faibles translations et disparaissent avec les mouvements réduits. Les illustrations et les pancartes restent les choix principaux.

## Recherche audio

Inventaires Commons consultés : 1 859 fichiers de la catégorie Arabic pronunciation et 13 806 de Lingua Libre pronunciation-ara ; dictionnaire WordData du commit Antura déjà retenu. Recherche des mots des 57 pancartes dans ces banques et conservation des locuteurs déjà référencés.

Ajout de 17 enregistrements : Antura (livres, meubles, hôpital, marché, stade, restaurant, boutique, gare), Shtooka / Nhaily Mustapha (police, hôtel, ferme, piscine, usine, port), Lingua Libre / Fjmustak (mosquée, blé, musée). Avec les fichiers existants, 25 pancartes sur 57 ont un enregistrement exact. Les autres conservent la synthèse arabe.

Les variantes verbales ذَهَبَ / ذَهَّبَ ne sont pas associées au nom ذَهَب ; ظَلَّ ne remplace pas ظِلّ. Pas de rapprochement runtime par seules consonnes. Les noms composés de commerces ne reçoivent pas le son de leur seul produit : `audio` reste associé au nom complet ; `signAudio` au mot effectivement affiché sur la pancarte. Le jeu lit la pancarte après l’arrivée, ce qui privilégie les enregistrements existants plutôt qu’une phrase entière synthétisée.

La provenance et la licence restent dans `data/prononciations.json` et les crédits construits. Contrôles de contenu/métadonnées et de lecture, sans prétendre à une validation phonétique humaine exhaustive. Traitement identique aux imports précédents : MP3 mono, silences de bord avec marge, -17 LUFS et plafond -1,5 dB, sans changement de hauteur ni de vitesse.

## Contrôles

- `test_city_audio164.py` : 756 missions (28 lettres × 9 étapes × 3 difficultés), toujours 3/4 choix ; 672 chemins et déviation minimale par rapport à la ligne droite ; attente de fin audio, réécoute ; lecture et décodage des 17 fichiers sans synthèse ; annulation et callback unique ; décor et précache.
- `test_city163.py` : six formats, cibles et résultats dans l’écran, sans chevauchement ni défilement ; neuf réponses, étape suivante, niveau suivant, rechargement, réécoute et mouvements réduits.
- `test_places162.py`, `test_quiz153.py` (mm), `test_micro_ux161.py` : banque partagée, réécoute, notes et composants conservés.

Les propositions de nouveaux jeux de l’onglet En ville restent celles décrites en recette 1.63, à sélectionner avant implémentation et ajout au parcours.
