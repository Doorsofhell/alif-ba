# Refonte graphique v0.81 — suivi

Branche : claude/project-thread-z1pw24 (depuis main v0.80). Non publiée en production.

## Décisions
- Une seule couche de style : `src/ui/refonte.css`, injectée par `tools/build.py` à la place du marqueur `/*REFONTE*/` (pas de fichier externe à précacher). Variables : couleurs, espacements (--sp-*), rayons (--r-*), ombres (--sh-*, --hi), animations (--t-*, --ease). Les anciens noms (--bg, --ink, --coral…) sont conservés et remappés sur la nouvelle palette.
- Contraste : texte blanc seulement sur corail foncé #e5483a pour du grand texte (≥ 24 px gras, 4,0:1) ; texte aubergine sur turquoise, or et crème.
- Renard : `FOXE()` redessiné (mêmes classes .hd/.ear/.eye/.pu/.st et mêmes états idle/think/ok/ko/zz + nouvel état `listen`), donc toutes les animations existantes restent valides. Plus de larmes : l'état ko = encouragement.
- Fin de partie : `lvEnd` pose `data-st` (0–3) sur l'écran ; un observateur ajoute renard + prénom + 3 étoiles réelles ; les étoiles « de manches » restent dans le compteur de la barre.
- Navigation inchangée (Parcours / Jeux / renard / Trésors / Parents).

## Fichiers touchés
src/ui/refonte.css (nouveau), src/index.html (FOXE, bloc JS « v0.81 », lvEnd data-st, play/voix → foxL, titre « Alif Ba », VERSIONS), tools/build.py, CHANGELOG.md.

## À produire (assets de remplacement)
- Décors illustrés par univers (jardin, plage, désert, forêt, nuit) : aujourd'hui SVG existants + cadre crème ; à remplacer par des décors WebP/AVIF + SVG.
- Illustrations de cartes de jeux : pictos actuels sur fond pastel ; à remplacer par des scènes dédiées (une par jeu).
- Renard : corps entier et poses (bienvenue, à toi, bravo, gagné…) comme sur la planche ; aujourd'hui tête + écharpe, 6 expressions.
- Médailles/album de la planche Trésors ; avatars de profils.

## v0.82 — icônes et images premium
- Images : src/img-flat (SVG d'origine) → tools/premium.py au build : dégradés par couleur, contours adoucis, relief (feSpecularLighting) et ombre portée. Les SVG d'origine ne sont pas modifiés.
- Icônes : tools/icons.py (idempotent) remplace les pictos des 25 tuiles, la navigation, maison, haut-parleur, étoile ; dégradés partagés dans un sprite après <body>.
- Limites : images toujours des SVG (pas de rendu 3D photoréaliste) ; icônes de commande (flèches, fermer, rejouer) restent en traits arrondis ; icônes internes des jeux anciens non refaites.
