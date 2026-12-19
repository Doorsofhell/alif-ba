# Recette web 1.56 — Panneau mystère d’écoute

## Périmètre

Le panneau validé est étendu aux neuf jeux d’écoute d’une lettre ou d’un son :

| Jeu | Réponse révélée à droite |
| --- | --- |
| Écoute et touche | Lettre choisie correctement |
| Ballons de syllabes | Lettre et voyelle entendues |
| Arrose la lettre | Lettre de la bonne fleur |
| Lettres qui tombent | Lettre attrapée correctement |
| Maison des lettres | Lettre de la bonne maison |
| Loto des sons | Lettre ou syllabe du tirage |
| Pêche aux lettres | Lettre du bon poisson |
| Course du chameau | Lettre ou syllabe entendue |
| Sons longs | Son ou mot recherché |

Le panneau reste également présent dans les trois jeux précédemment harmonisés : Chasse aux points, Vrai ou faux et Voyelle magique en mode défi. Les autres activités à indices visuels, séquences, tracés, mémoire, histoires ou calendriers conservent leurs présentations propres.

## Comportement commun

L’image est floutée et accompagnée d’un point d’interrogation à gauche. Le bouton d’écoute est seul à droite avant réponse. Après réussite, la même image devient nette avec le mot arabe ; la lettre, la syllabe ou le son recherché apparaît à droite, avec une commande de réécoute. Une erreur laisse l’image floutée et la réponse masquée.

Le rendu réutilise `letterPairPrepare`, `showWordExample` et `.gtl.word-example.ex`. Le mot, l’image et le son sont choisis ensemble au début de la question, puis conservés lors de la révélation. Les règles de jeu, les choix de réponse et les clés de progression ne changent pas. Le loto garde sa grille et sa notation globale.

## Choix ergonomiques et visuels

- Portrait : panneau large au-dessus des choix ou de la scène, coins et couleurs existants, image et texte contrasté conservés.
- Paysage : panneau à côté du jeu pour maintenir des cibles confortables et éviter d’écraser les cartes ou décors.
- Écoute principale de 72 à 96 px ; commande après réussite d’au moins 48 × 48 px.
- Titres, étoiles, personnage jouable, fleurs, village, poissons, ballons, cases du loto et renard conservés.
- Le bouton de réécoute du panneau reste visible même lorsque le renard mutualise les autres commandes.
- Mouvements réduits respectés ; aucune nouvelle illustration ni aucun son ajouté.

## Validation

- Construction : `python3 tools/build.py`.
- `test_audio_mystery156.py` : neuf jeux, bonne et mauvaise réponse, réponse masquée avant choix, image avant/après identique, réécoute après réussite, cible d’au moins 48 px ; écrans 360×640, 390×844 et 844×390 ; inspection visuelle des captures.
- `test_quiz153.py`, filtre des huit quiz concernés : parties réelles de neuf réponses avec quatre succès et cinq erreurs, étoiles et résultat conservés.
- `test_ui154.py` : non-régression des trois panneaux déjà présents, menus et clavier.
- Contrôle complémentaire du panneau en mode sombre.

Livraison web uniquement. Les propositions de boutons Retour restent en attente de validation.
