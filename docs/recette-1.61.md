# Recette 1.61 — petits détails ludiques

Trois priorités appliquées par un composant commun `micro-ux.js` :

- Pression visuelle des cartes fixes, au toucher et au clavier, puis retour doux. Les gestes de défilement, l’annulation du pointeur et la perte de focus effacent l’effet. Pas de nouvelle action ni de délai avant la réponse. Les menus et cibles mobiles gardent leurs animations et gestes existants.
- Ondes sur un seul haut-parleur visible pendant la lecture réelle. Les enregistrements utilisent leurs événements playing/ended/error/pause ; la synthèse utilise start/end/error, avec le même jeton d’annulation que le lecteur. Une voix encore en préparation n’allume pas l’indicateur. Réécoute, erreur, fermeture d’écran et ancienne notification tardive ne laissent pas d’ondes actives.
- Locomotive qui arrive au nouveau tour, passage d’une vague en pêche et brève poussière dans la course ; ailleurs, léger fondu du panneau mystère. Les boutons de réponse statiques restent à leur place. Les déplacements et départs déjà présents sont conservés.

Aucun son supplémentaire, aucune modification des voix, réponses, scores ou clés de progression. Pas de contour vert ni de nouvel élément masquant les images. Les mouvements réduits remplacent la pression par un changement d’opacité, gardent l’état de lecture accessible et suppriment les nouvelles transitions de scène. Le script est versionné et précaché pour le fonctionnement hors connexion.

Contrôles :

- Construction complète, syntaxe JavaScript et `git diff --check`.
- `test_micro_ux161.py` : pression, geste déplacé/annulé, clavier, boutons désactivés et exclusion des cibles mobiles ; lecture réelle MP3, synthèse différée, réécoute, erreur/repli, ancien callback et écran fermé ; transitions des trois scènes en portrait/paysage, stabilité des choix, nettoyage des particules et mouvements réduits.
- `test_quiz153.py`, sélection gm,xt,xp,xr : neuf réponses, quatre bonnes/cinq erreurs, étoiles et résultat conservés.
- `test_recorded_audio157.py` : priorité des enregistrements, voyelles exactes, secours arabe, annulation et cache hors connexion.

Publication web 1.61. L’APK reste une génération distincte.
