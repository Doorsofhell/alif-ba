# Audit des images et des sons — 1.43

## Périmètre des illustrations

La version 1.42 a remplacé les **280 fichiers des mots** et les **38 vignettes
d’entrée des jeux et gardiens**. Elle n’a pas remplacé tous les dessins intégrés
directement dans `src/index.html`.

| Contenu interne | Source | État |
| --- | --- | --- |
| 10 personnages de la famille | `FM`, `fmS` | SVG internes conservés ; la vignette d’entrée Famille est redessinée |
| 10 parties du corps | `TB`, `tbS` | SVG internes conservés |
| Corps interactif | `BODSVG`, `BODZ` | Dessin et zones tactiles conservés |
| 55 scènes de phrases | `PU`, `puS` | Personnages de famille et éléments emoji conservés |
| Histoires illustrées | `HIST` | Illustrations emoji conservées |
| Couleurs, nombres, calendrier | `CK`, jeux associés | Éléments pédagogiques internes conservés |
| Décors, gardiens et animations dans les jeux | générateurs SVG | Dessins internes conservés ; leurs vignettes d’entrée sont redessinées |

Les personnages familiaux servent aussi aux mots d’exemple et aux scènes de
phrases. Leur prochaine refonte devra couvrir ces usages communs sans modifier
les mots, liens de parenté ou zones tactiles du corps. Les lettres, chiffres et
couleurs pédagogiques doivent garder un rendu exact.

## Corrections fonctionnelles

- L’exemple suit désormais le mot lié à l’image affichée sur la carte, au lieu
  d’utiliser une seconde sélection indépendante parmi les mots de la lettre.
- Le composant existant `.gtl.ex` réunit vignette et mot arabe. Il est réutilisé
  pour les gardiens, le Memory, la Maison des lettres et la Chasse aux points,
  reste visible en paysage et sans renard. Les ballons, fruits et jeux de mots
  utilisent ce même affichage de retour quand ils prononcent un exemple.
- Dans les gardiens, l’exemple apparaît **après** la réponse correcte ; il ne
  révèle pas le mot pendant une question d’identification. Une question portant
  seulement sur une lettre reçoit ensuite un mot de cette lettre.
- Les épreuves qui demandent de reconnaître une lettre ou un son gardent leur
  consigne sonore d’origine, y compris les comparaisons intentionnelles du
  Vrai/Faux. Un son de lettre n’est pas assimilé à un nom d’objet.
- Les exemples différés ne se lancent pas dans un écran fermé ou une autre
  session du jeu. Le Memory et les gardiens attendent les sons avant de continuer.
- Le repli TTS d’un mot reste dans le même jeton de lecture au lieu d’annuler
  involontairement la suite pédagogique.

## Limites de l’audit

La concordance contrôlée ici porte sur les associations de données et leur
exécution (image, libellé arabe, fichier audio ou texte de synthèse). Les
20 associations des mots additionnels provenant d’Antura correspondent au
référentiel arabe normalisé. Il ne s’agit pas d’une validation phonétique
humaine exhaustive des enregistrements. La synthèse dépend de la voix arabe
disponible sur l’appareil.

## Ambiance d’accueil

Le moteur audio existant gère dix boucles originales non musicales de nature,
le monde visible de la carte, le volume principal et un réglage nature séparé.
Pas de superposition avec la musique des jeux. Mise en sourdine pendant une
parole, arrêt dans les jeux, dialogues, étoiles et en arrière-plan. Les fichiers
sont inclus dans le cache hors connexion. Un geste initial reste nécessaire
selon les règles du navigateur.

## Vérification

`tools/test_word_examples.py` vérifie la correspondance carte/exemple/lecture,
le composant partagé du Memory et des dix gardiens à trois tailles d’écran,
ainsi que la priorité vocale, les réglages et le cycle pause/reprise de la nature.
Les suites existantes restent les contrôles de non-régression.

`tools/test_letter_feedback.py` répond réellement dans 16 jeux de lettres et
sons, puis termine un mot à construire et une grille de mots croisés, pour
vérifier le même composant et les associations arabes/images.
