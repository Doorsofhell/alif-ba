# Recette 1.68

Vignette et titre : asset généré selon la charte, composition enfant/besoin/boulangerie sur fond transparent. Image d’origine conservée ; conversion WebP à 188 Kio, sans redimensionnement. Une entrée dédiée dans l’inventaire, le manifeste, les styles et le module commun des vignettes ; 39 vignettes et cache hors connexion complet. Le nouveau titre « Où aller ? » conserve l’identifiant `nb` et tous les scores/voyages existants.

Affichage : le masquage CSS jusqu’à la fin de la voix causait une attente systématique visible. Les bâtiments sont maintenant rendus dès la question, mais le clic et le clavier sont toujours protégés par l’état `awaiting`. Le préchargement `AlifPlaces.warm()` charge et décode les quatre atlas et le décor pendant le temps libre et dès l’ouverture du sélecteur, une seule fois ; aucune attente ajoutée au lancement du jeu. La caméra, les tracés et les proportions ne changent pas.

`test_city_display168.py` vérifie les deux jeux sur quatre formats, les bâtiments visibles pendant une voix retenue, la sélection bloquée puis activée, le rendu sous 250 ms sur deux frames (10–172 ms observés en local, pas une garantie réseau), les atlas anticipés sans nouvelles requêtes lors des questions, la vignette distincte et le titre, le cache et l’absence de défilement/erreurs JS. `test_city163.py` passe sur six formats, avec déplacements réels, continuité, résultats, réécoute et sauvegardes. Build, syntaxe JS et diff vérifiés.

La latence d’un premier téléchargement reste dépendante du réseau. Les quatre propositions de chemins sont des maquettes de choix et ne sont pas intégrées à cette version.
