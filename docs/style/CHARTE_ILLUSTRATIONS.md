# Alif-Ba — Charte des illustrations

Référence : **AB-ILLUSTRATIONS-2026-12-19-v1**, validée par Youssef.

![Référence visuelle validée](illustrations-reference.png)

Cette charte est utilisable avec ChatGPT et Claude. Elle sera reliée au master prompt quand son emplacement sera fourni ; elle ne remplace pas un master prompt existant.

## Style commun

- Dessin animé chaleureux pour enfants, avec des formes arrondies et des contours brun chaud bien lisibles.
- Volume doux, deux ou trois valeurs d’ombre, lumière en haut à gauche et reflets discrets.
- Animaux expressifs, tête légèrement agrandie, yeux doux et anatomie reconnaissable.
- Détails simplifiés : pas de microtextures, de poils dessinés un par un ou de pores photographiques.
- Objets, aliments et plantes sans yeux ni bouche ajoutés.
- Même finition pour toutes les catégories ; aucune dérive vers le photoréalisme, le manga, le clipart plat ou le plastique brillant.
- Asset carré, fond transparent, sujet entier et centré, marges de sécurité ; aucun texte, logo, étiquette ou bordure non demandé.
- Le dessin doit être reconnaissable à 64 pixels. Les personnages humains sont habillés et présentent des apparences variées.

## Palette

Ivoire `#fff6e4`, prune `#2a1f3d`, émeraude `#20b486`, corail `#ff6b5b`, or `#ffc23a`, bleu `#2f8cff`. Les couleurs naturelles du sujet restent prioritaires.

## Sens pédagogique

Lire le mot arabe et le français dans `data/contenu.json`. Conserver exactement l’association fichier/mot/son. Vérifier les ambiguïtés : grue de chantier, côte anatomique, mèche de bougie, casque de protection. Différencier mûre/raisin, datte/raisin sec et les espèces animales proches.

## Continuité entre modèles

Toujours joindre la référence visuelle ci-dessus quand l’outil le permet. Le prompt seul ne garantit pas des images identiques entre deux modèles. Comparer chaque résultat à cette référence et régénérer les écarts avant intégration. Ne pas remplacer discrètement les illustrations par des emojis ou des SVG génériques.

Toute nouvelle direction artistique nécessite la validation de Youssef et un nouvel identifiant de charte.

## Prompt commun à copier dans ChatGPT ou Claude

```text
Projet Alif-Ba. Applique la charte AB-ILLUSTRATIONS-2026-12-19-v1.
Ouvre et utilise la référence visuelle jointe avant de dessiner.

Sujet : [mot français].
Mot arabe et sens précis : [mot arabe + désambiguïsation].
Identifiant à conserver : [fichier].

Reproduis le style de la référence : dessin animé pour enfants,
formes douces, contours brun chaud, volume doux en deux ou trois
tons, lumière en haut à gauche, couleurs naturelles et joyeuses.
Animaux expressifs avec une anatomie cohérente. Aucun visage ajouté
aux aliments, plantes ou objets. Détails simplifiés et même finition
que les autres illustrations d’Alif-Ba. Lisible à 64 pixels.

Fond transparent, format carré, sujet entier et centré, marges de
sécurité. Aucun texte, titre, étiquette, logo ou décor non demandé.
Exclus : photoréalisme, manga, clipart plat, plastique brillant,
microtextures, yeux démesurés, erreurs d’anatomie ou de sens.

Compare le résultat à la référence et au mot arabe. Corrige les
écarts avant livraison. Si la référence ou un outil de génération
n’est pas disponible, signale-le sans inventer une autre direction.
```

## Lots et intégration

Les vignettes de jeux suivent exactement le même style. Illustrer l’action ou le thème du jeu avec une composition simple ; conserver les libellés existants sous les tuiles. Ne pas inventer de lettres arabes, de mots ou de chiffres dans l’image. Pour un gardien, respecter l’animal et le monde définis dans le jeu.

- Fixer l’ordre et les identifiants avant génération. Pour un atlas : grille régulière 4 × 4, seize cellules égales, aucun débordement.
- Contrôler chaque cellule et le sens des mots, pas seulement la planche entière.
- Conserver les sources précédentes comme repli et les données de progression.
- Tester l’affichage dans les jeux, en petit format et hors connexion, puis versionner.

## Personnage et cartes — complément 1.45

Le joueur est incarné par un enfant complet, fille ou garçon selon son profil, avec la tête de son avatar (photo personnelle comprise). Les accessoires, gestes et poses varient avec l’activité ; tenues, proportions et finition restent communes. Les planches de corps sans tête sont des sources techniques de composition, pas des illustrations à montrer seules. `playerActor` assure la composition partagée.

Les personnages du jeu de la famille sont une famille illustrée distincte du joueur, présentée comme un jeu de cartes. Les images ne portent pas de texte inventé : les noms arabes sont écrits et prononcés par l’application.
