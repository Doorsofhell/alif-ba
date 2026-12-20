# Recette 1.65 — Trident et orientation

Le départ de la scène est recentré, quelle que soit la position mondiale sauvegardée. Tous les chemins d’une étape partagent exactement la même portion initiale, puis se séparent à une jonction unique. Le rendu dessine une seule fois cette portion ; chaque trajectoire de marche conserve la concaténation complète du départ jusqu’au lieu choisi. Les points d’arrivée restent ceux du voyage mémorisé, sans remise à zéro des niveaux ni des scores.

Les bâtiments latéraux sont remontés pour éviter les trajets presque horizontaux au ras du bas de l’écran. La répartition conserve trois destinations en trident, quatre en éventail selon la difficulté. Les courbes et la jonction possèdent huit variantes. Portrait et paysage ajustent la taille des illustrations, des lettres et du personnage sans ajouter de défilement ni recouvrir les pancartes.

`AlifPlaces.walkFrames` calcule la position et le sens de marche depuis les points réels du chemin. Le groupe contenant tête et corps est retourné horizontalement lorsque le mouvement change de sens ; les changements sont discrets afin de ne pas aplatir le personnage. La même règle s’applique au retour et aux mouvements réduits. La direction est conservée dans la sauvegarde de voyage ; les anciennes sauvegardes restent acceptées.

Contrôles :
- `test_trident165.py` : six formats, trois/quatre cibles lisibles, départ centré, jonction commune et destinations au-dessus de la jonction ; huit tracés distincts ; 246 points de direction ; marches réelles gauche, droite et retour, sans déformation ; composition tête/corps conservée.
- `test_city163.py` : limites d’écran, absence de chevauchement/défilement, neuf réponses, continuité après erreur/réussite, niveau suivant et rechargement, résultats et mouvements réduits.
- `test_quiz153.py` avec `QUIZ_ONLY=mm` : neuf choix, étoiles pleines/vides et résultat conservés.

Les sources audio, fichiers enregistrés et règles d’attente de fin de prononciation de la version 1.64 ne changent pas.
