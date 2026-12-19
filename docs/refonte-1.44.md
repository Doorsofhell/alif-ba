# Refonte web 1.44

## Contenu et droits

Le catalogue comporte 100 textes courts originaux, chacun avec trois lignes en
arabe classique vocalisé et une aide française. Dix textes par thème ; chacun
se joue dans les trois difficultés, soit 300 niveaux. Les titres, résumés et
textes peuvent être relus dans `data/stories/catalogue.txt`. Le fichier JSON est
produit et validé par `tools/prepare_stories.py`.

Les thèmes sont : maison et famille, animaux du jardin, médina et souk, nature
et saisons, mer et rivage, désert et oasis, repas, école et amis, voyages au
Maroc, fêtes et partage. Cinquante mini-histoires et cinquante comptines courtes.

Ces textes sont des créations pédagogiques originales Alif Ba, proposées sous
CC0 1.0 ; ils ne sont pas présentés comme des comptines traditionnelles ni comme
la transcription d’un répertoire oral marocain. Aucun texte moderne, arrangement
musical ou enregistrement extérieur n’a été repris. Les comptines sont lues ;
cette version n’ajoute pas de chant enregistré. Le vocabulaire a été adapté à
un univers marocain et arabe, dans la langue validée par l’utilisateur.

La référence patrimoniale consultée, sans reproduction dans ce catalogue, est
*Moorish Literature*, René Basset, 1901, Project Gutenberg n°10085. Le fichier
Commons *Ary tekchbila تكشبيلة.oga*, Lucyin, 2022, est sous CC BY-SA 4.0 et en
darija : il n’est pas incorporé à cette version en arabe classique.

## Composants communs

- Sélecteur de niveaux, persistance, étoiles et fin de partie existants.
- Deux, trois ou davantage de rébus selon la difficulté ; deux à quatre choix.
  Une image choisie ouvre les mots ; une bonne réponse remplace l’image par le
  mot et réutilise `flyStar` depuis l’image vers le compteur.
- `readFill` réutilise `puFill`, avec démarrage et fin liés à l’énoncé vocal.
  Les frontières de mots du moteur sont exploitées quand disponibles. Le
  balayage interne reste estimé lorsque le moteur ne fournit pas d’alignement
  phonétique ; il ne s’agit pas d’une synchronisation phonème par phonème.
- L’animation syllabique `animateBuiltWord` est partagée entre Construis le mot
  et Mot mystère ; les lettres sont assemblées puis le mot complet est lu.
- Les exemples agrandis restent dans la zone de jeu pour les dispositions
  concernées, sans remplacer le titre ni doubler un mot déjà affiché au centre.

## Calendrier et progression

Les jours utilisent un véritable mois calendaire avec sept colonnes et les
bonnes dates. Les mois utilisent les douze mois grégoriens en arabe classique,
avec une vue annuelle. Chaque activité possède trois difficultés et dix niveaux.
Les dix jeux thématiques d’histoires et les mois sont ajoutés aux mondes, au
résumé des étoiles, aux menus et au suivi parental. Les clés des anciens jeux
ne changent pas. Les marques de lecture des anciennes histoires restent en
stockage, sans être converties en réussites sur les nouveaux textes.

Un marqueur par enfant mémorise les mondes dont le gardien était déjà vaincu
avant l’intégration ; ils restent ouverts. Les nouveaux profils suivent le
parcours complet. Aucun score n’est inventé pour les nouveaux contenus.

## Présentation et audio

Les sprites jouables du train, des wagons, des maisons et des ballons ont été
générés depuis les vignettes et la référence validées. Les lettres restent du
texte rendu par le programme, jamais du texte généré dans l’image. Le personnage
jouable suit l’avatar ou la photo de l’enfant dans les maisons, le labyrinthe,
la course et le collecteur de lettres. Les guides, adversaires et silhouettes pédagogiques restent distincts.

Six ballons sont affichés, avec des chiffres distracteurs, plus de temps et un
départ plus bas. Les effets pop et vapeur sont des créations originales courtes,
sans échantillons externes. Le moteur commun respecte le réglage des effets et
la priorité des paroles. Le niveau de nature est multiplié par 2,5 (+7,96 dB),
sans effacer les préférences ni supprimer sa mise en sourdine pendant une voix.

Le bouton Retour demande confirmation avant sortie. Android possède un pont de
fermeture explicite. Un navigateur ne permet pas toujours de fermer son onglet
par code ; un message de fin le précise si le retour ne peut pas quitter la page.

## Livraison et contrôles

L’APK 1.43, signé et vérifié, a été livré avant cette refonte. Il reste inchangé
et disponible à son lien public. Le code Android de la version suivante est
versionné 1.44 ; il n’écrase pas l’APK 1.43 déjà livré.

Contrôles : 300 niveaux d’histoires affichés, scénario complet avec erreur puis
réussite, prononciation exacte du texte sélectionné, 148 ouvertures d’activités
sur quatre formats, remplacement et animation communs des mots, profils et photos,
calendriers, étoiles et isolation des profils, mode hors connexion, repli SVG,
ancien fichier audio en cache, confirmation Retour et effets audio décodés.
