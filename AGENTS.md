# Alif Ba — règles de modification

- Réutiliser les composants et comportements existants avant d’en créer un.
  Toute évolution commune doit bénéficier à tous les jeux au principe similaire.
- Respecter les couleurs, formes, typographies, tailles tactiles et animations
  de l’application. Les illustrations suivent `docs/style/CHARTE_ILLUSTRATIONS.md`.
- Pour un mot prononcé après un choix, afficher ensemble ce mot arabe et sa
  vignette dans le composant commun existant `.gtl.ex`, via `showWordExample`.
  Conserver la correspondance entre le mot, l’image et le son. Ne pas révéler
  une réponse avant le choix dans les jeux où l’enfant doit la trouver.
- Préserver les profils, progressions, réglages, sons pédagogiques et le mode
  hors connexion. Vérifier les écrans portrait et paysage concernés.
- Versionner les modifications, mettre à jour le journal et exécuter les
  contrôles adaptés avant publication.

- Le titre du jeu reste identifiable. Dans les dispositions avec un exemple central, utiliser la variante agrandie du composant commun, sans répéter le mot dans le titre.
- Le personnage jouable reprend le portrait de l’enfant. Conserver les guides, adversaires et personnages de fiction quand ils ont un rôle distinct.
- Limiter les points de pagination à cinq ; au-delà, utiliser le compteur de page commun.

- Personnage jouable commun : corps complet, fille ou garçon selon le profil, tête de l’avatar personnel. Garder les mêmes tenues et proportions ; adapter les poses et accessoires à l’action (marcher, courir, attraper dans un seau, arroser, tirer, pêcher assis). Ne pas coller seulement une pastille sur un véhicule ou un animal.
- Les résultats de niveaux réutilisent `decorateLevelEnd` et la vignette réelle du jeu. Boutons centrés légendés ; aucune modification des règles ou clés de progression pour une retouche visuelle. À configuration identique, conserver toujours le même nombre d’étoiles dans tous les jeux : les quiz utilisent les neuf questions de `QUIZ_ROUNDS` et neuf étoiles, en partie comme dans le bilan. Une étoile pleine par réussite, une étoile vide bien visible par échec ; les activités de configuration différente gardent leur notation propre. Réutiliser `gPilotStars` pour tous les quiz.
- Masquer le rendu du parcours derrière une activité et privilégier les transformations pour les déplacements. Mesurer les saccades avant d’attribuer une cause.

- Garder la navigation principale à quatre entrées. Histoires et comptines possède son onglet dans Jeux, sans entrée supplémentaire sur l’accueil.
- Une seule maison Accueil par écran : illustration existante, sans cercle. Ne pas la dupliquer dans les résultats, le menu du renard ou la barre inférieure.

- Règle permanente d’ergonomie : tous les écrans restent aérés, jamais condensés ni surchargés. Garder des marges généreuses, une hiérarchie claire et de grandes zones tactiles. Si le contenu ne tient pas, privilégier un défilement lisible ou plusieurs étapes plutôt que réduire les cartes, illustrations et textes. Les animations restent discrètes, brèves et ne masquent jamais les choix ni les consignes. Vérifier ce principe sur petit écran et en paysage.

- Lieux : réutiliser `data/places.json` et `AlifPlaces` pour les pancartes, choix et chemins. Distinguer l’initiale de la pancarte du nom complet du lieu ; ne proposer une variante comme mot-image que si elle est sans ambiguïté. Réécoute d’image : passer par `AlifImageReplay`, préserver les actions des cartes de réponse et ne jamais prononcer la réponse cachée d’une image mystère.

- Ville des lettres : écran de jeu sans défilement, sans panneau de mot supplémentaire. Conserver les grandes illustrations et leurs pancartes ; libérer l’espace en simplifiant l’en-tête. Le trajet est continu après chaque réponse et entre les niveaux, avec reprise par profil et difficulté. Les jeux futurs de ville réutilisent `AlifPlaces`, le personnage et les chemins, avec une règle et une disposition propres.

- Ville : jamais d’étape à destination unique ; toujours 3 ou 4 choix après la fin de la prononciation. Tous les chemins restent sinueux, y compris les petites branches et les lettres droites. Privilégier de nouveaux lieux parmi ceux de la banque à chaque étape. Réutiliser les enregistrements exacts des banques déjà retenues pour le mot de la pancarte ; conserver les voyelles, la chadda et le secours arabe pour les mots absents. Le décor reste discret et hors des zones de choix.

- Chemins de ville : départ centré en bas, portion commune et embranchements en trident (éventail à quatre choix), destinations remontées pour dégager le bas de l’écran. Varier les courbes en conservant cette structure lisible. Pendant la marche, orienter ensemble tête et corps selon le déplacement réel, retour compris ; éviter les interpolations qui aplatissent le personnage.

- Comprendre le besoin : réutiliser le contrôleur de ville et `AlifNeeds` avec `data/needs.json`. Garder exactement le même texte arabe pour la consigne écrite et prononcée, accompagné d’une instruction française courte. Toujours trois lieux espacés, sans défilement ; disposition propre et voyages/scores indépendants. Exclure des distracteurs toutes les destinations également plausibles et les illustrations alias. Préférer un enregistrement exact validé ; conserver la synthèse arabe pour les demandes absentes, sans assembler artificiellement des mots aux flexions différentes.

- Ville et Où aller ? : afficher les bâtiments dès le premier rendu, sans attendre la fin audio ; seule la sélection attend la prononciation. Anticiper le chargement des atlas communs via `AlifPlaces.warm()` et préserver les clés de scores lors d’un changement de titre. La vignette « Où aller ? » a son asset dédié, sans badge ajouté sur le libellé.

- Chemins validés 1.69 : sentier naturel (proposition 1) pour La ville des lettres ; pavés arrondis (proposition 2) pour Où aller ?. Utiliser `AlifPlaces.surface` pour leur finition ; garder les trajectoires de marche distinctes du décor visuel et dégager la jonction des pavés superposés.

- Fin des quiz : réutiliser l’écran de résultat et les actions existantes. Afficher le prénom, un encouragement ou des félicitations adaptés au score, la synthèse étoiles/temps/record et Rejouer/Suivant selon les disponibilités existantes. Ne pas modifier le calcul des scores ni les règles de progression pour une amélioration visuelle.

- Enrichir uniquement le parcours existant avec `AlifMapRewards`, à partir des meilleurs résultats sauvegardés par enfant. Aucun cumul par rejeu, aucune scène de jardin ajoutée dans un jeu ni dans le bilan. Chemins, positions des niveaux et actions inchangés ; décors non interactifs et surprises brèves hors des contrôles.
- Tous les exercices à réponse évaluée utilisent le moteur commun `scoreInit` / `scoreAnswer` / `scoreReject` / `scoreFinish` : neuf questions, étoile pleine par réponse juste, étoile vide par réponse fausse, puis question suivante. Écoute et touche ne possède plus de notation parallèle. Vérifier la première prononciation et le haut-parleur de chaque jeu ; ne jamais réactiver les anciens fichiers écartés.

- Images pédagogiques interactives : inventorier le nom arabe exact et son enregistrement avec `tools/audit_image_audio.py`. Conserver les voyelles et la chadda ; ne jamais déduire une correspondance audio des seules consonnes en lecture. La ville prononce le nom de la pancarte à l’arrivée et en réécoute, sans couper le son par la question suivante.

- Compléments des noms illustrés : utiliser les enregistrements libres existants de Wikimedia Commons, Lingua Libre et du Wiktionnaire. La génération payante de ces noms a été refusée. Vérifier le sens et la vocalisation des homographes avant toute association explicite.

- La voix des noms illustrés peut différer des voix déjà intégrées. Choisir une diction intelligible, un mot isolé et un niveau sonore homogène ; la continuité du timbre et l’identité du locuteur ne sont pas des critères d’exclusion. Garder les associations vocales existantes qui fonctionnent.

- Tant qu’un contenu n’a pas d’enregistrement, conserver systématiquement la synthèse vocale arabe commune, également après échec d’un fichier. Une liste de voix vide ou incomplète ne doit pas empêcher la demande de lecture avec `lang="ar-SA"` ; ne jamais lui affecter explicitement une voix française.

- Deux villes : afficher sous les lieux la traduction française exacte de la pancarte (`signFr`), distincte du nom du commerce. Où aller ? présente le besoin illustré, traduit et réécoutable ; sa consigne vocale explique la recherche et le déplacement. Après une réussite, réutiliser `showWordExample` pour un mot illustré commençant par l’initiale du lieu, sans couper sa prononciation ni modifier le score.

- Villes : aucun rejeu de consigne sur le décor. Une seule demande active par question ; une réécoute explicite annule la précédente et répète l’arabe. Borner l’attente audio et invalider les rappels d’une ancienne question. Ne jamais réintroduire les fichiers de `rejected_recordings`, dont le dauphin Fjmustak signalé.
