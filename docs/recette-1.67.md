# Recette 1.67 — Comprendre le besoin

Le nouveau jeu réutilise le contrôleur de déplacement de La ville des lettres. Les sélecteurs et sauvegardes sont isolés ; le comportement du jeu précédent et sa clé `cityJourney.<profil>.<difficulté>` restent conservés. Le nouveau voyage utilise `cityJourney.<profil>.nb.<difficulté>`. Les choix sont affichés à la fin de la prononciation. Le texte arabe écrit est le texte passé au lecteur commun ; le bouton haut-parleur le répète. La pancarte du lieu est prononcée à l’arrivée et à la réécoute du bâtiment choisi.

Les 28 besoins possèdent trois formulations. Les dix niveaux introduisent progressivement les thèmes et incluent de la révision ; neuf questions, trois illustrations distinctes et une destination valide affichée. Les autres lieux pouvant satisfaire le besoin sont exclus des mauvaises réponses, ainsi que les variantes d’une même illustration. Les demandes de la banque sont vérifiées au build : références de niveaux et lieux, textes et fichiers audio exacts. Seize mots simples sont enregistrés ; les autres formulations passent par la synthèse arabe existante.

Validation navigateur :

- `test_needs167.py` : six formats de 320×568 à 1024×768, consigne arabe longue, grandes cibles sans chevauchement, sans panneau supplémentaire ni défilement. Trente niveaux et 270 questions vérifiés pour les choix ; neuf déplacements réels avec une erreur, résultat 8/9, niveau suivant, voyage indépendant, bascule entre jeux, absence de nouveaux identifiants dupliqués, entrée Lettres et intégration aux trente mondes. Conservation des mondes achevés sans attribution de score neuf. Boutons de résultats visibles en petit portrait et paysage.
- `test_city163.py` : jeu précédent, six formats et 3/4 choix, neuf déplacements, continuité après réponse/niveau/rechargement, séparation des difficultés, réécoute, transition de caméra et mouvement réduit.
- `test_trident165.py` : six formats, trident partagé, huit variantes, 246 orientations, marche réelle gauche/droite/retour sans écrasement, tête et corps cohérents.
- `test_story_tab160.py` : dix thèmes directs, sélecteurs de niveaux, rotation, retour et Échap, scores, navigation principale à quatre boutons.
- Build et syntaxe JavaScript des modules valides ; `git diff --check` sans erreur.

Publication web uniquement. Les fichiers APK existants sont conservés.
