# Recette web 1.54

## Menu inférieur

Les quatre entrées du menu principal et les boutons de la barre contextuelle du renard utilisent `menuTap`. Le bouton entier s’écrase légèrement, saute et se balance pendant 280 ms ; ses voisins restent immobiles. L’action intervient ensuite, ce qui conserve le bouton visible pendant son animation. Les clics multiples sont protégés. Les actions programmatiques existantes restent immédiates. Avec les mouvements réduits, un fondu de 80 ms remplace le déplacement.

## Lettre et image mystère

Chasse aux points, Vrai ou faux et Voyelle magique en défi partagent le même panneau : moitié gauche pour l’image associée, moitié droite pour la lettre déjà affichée par le jeu. Les choix conservent leur position. Une image fortement floutée et un point d’interrogation flottant occupent la partie gauche avant la réponse.

Une bonne réponse révèle la même image avec une courte animation et son mot arabe. Le rendu réutilise le composant commun `.gtl.word-example.ex` et conserve la correspondance mot/image/son. Une erreur laisse l’image floutée. Le titre reste identifiable. Le mode libre des voyelles conserve son affichage et ses commandes.

Les jeux audio qui demandent de retrouver une lettre sans l’afficher au préalable, ainsi que le tracé et les grilles, conservent leur présentation : ce panneau n’y révélerait pas la même information et pourrait dévoiler une réponse ou réduire la surface nécessaire à l’activité.

## Contrôles

- Construction avec `python3 tools/build.py`.
- `CHROMIUM_PATH=... python3 tools/test_ui154.py` : activation des quatre boutons principaux et des quatre boutons contextuels ; action après animation, voisins immobiles, activation clavier et mouvements réduits ; panneaux des trois jeux en portrait/paysage, image avant/après identique, aucune révélation après erreur, choix stables et mode libre préservé.
- Quiz des trois jeux concernés : sélections correctes/incorrectes et résultats conservés.

Les nouvelles illustrations Retour sont uniquement proposées à la validation ; aucun remplacement sans choix explicite. Aucun APK produit.
