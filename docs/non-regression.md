# Liste de non-régression — Alif Ba

À rejouer à chaque nouvelle version, sur mobile (≈390 px) et ordinateur (≈1200 px), thèmes clair et sombre.

## v0.1 — Écran des lettres et Nouveautés (14/12/2026)
- [ ] L'écran d'accueil affiche les 28 lettres, en deux groupes : « Sons que tu connais déjà » (17 lettres, 1 étoile) puis « Sons nouveaux » (11 lettres, 2 étoiles), rangées de droite à gauche.
- [ ] Aucune barre de défilement horizontale sur mobile ; le titre « أَلِف بَاء Alif Ba » tient sur une ligne.
- [ ] Toucher une lettre ouvre sa fiche (grosse lettre, nom, mot en arabe + traduction) et dit le nom de la lettre en arabe.
- [ ] Toucher la grosse lettre rejoue le son ; toucher le mot dit le mot en arabe.
- [ ] Les flèches passent à la lettre suivante / précédente (et les touches ← → sur ordinateur) ; la maison (ou Échap) revient aux lettres.
- [ ] Une étoile apparaît sur chaque lettre déjà écoutée et reste après rechargement (sur le même appareil).
- [ ] Le bouton cadeau affiche la version (v0.1) ; il ouvre « Nouveautés » avec la liste des versions ; le point rose disparaît après ouverture.
- [ ] Les sons manquants passent par la synthèse vocale ; si l'appareil n'a pas de voix arabe, un message pour les parents l'explique (pas d'erreur).
- [ ] Aucune erreur dans la console.

## v0.2 — Version installable, vraies voix, images, crédits (14/12/2026)
- [ ] L'adresse https://doorsofhell.github.io/alif-ba/ s'ouvre dans un navigateur, hors de Claude.
- [ ] Chrome Android / ordinateur : le bouton bleu « Installer » apparaît et installe l'app avec l'icône ب ; Safari iPhone : Partager > Sur l'écran d'accueil donne la même icône.
- [ ] Après une première ouverture, l'app s'ouvre et marche en mode avion (lettres, sons, images).
- [ ] Le nom de chaque lettre est dit par la voix enregistrée (fichier audio), pas par la synthèse.
- [ ] Les mots avec enregistrement (جَمَل, دُبّ, ذِئْب, شَمْس, عَيْن, غَزَال, فِيل, كَلْب, مَوْز) utilisent la voix enregistrée ; les autres la synthèse.
- [ ] Chaque mot affiche son image (sauf رُمَّان, sans image pour l'instant).
- [ ] Le lien « Crédits » ouvre les crédits (Antura CC BY 4.0, Fluent Emoji MIT, police OFL) ; Échap ou ✕ les ferme.
- [ ] Une nouvelle version publiée remplace l'ancienne au rechargement suivant (le cache change de nom).

## v0.3 — Jeu « Écoute et touche » (14/12/2026)
- [ ] Le gros bouton jaune 👂 « Écoute et touche » sur l'accueil lance une partie de 10 manches.
- [ ] À chaque manche, la lettre est dite par la voix enregistrée ; le bouton haut-parleur la répète.
- [ ] 3 cartes d'au moins 80 px, jamais deux lettres de la même famille de forme (ب ت ث ن ي, ج ح خ, د ذ, ر ز, س ش, ص ض, ط ظ, ع غ, ف ق).
- [ ] Mauvaise carte : elle tremble et devient grise, on peut réessayer ; bonne carte : confettis, son joyeux, étoile qui vole vers le compteur.
- [ ] Les points de progression avancent ; après 10 manches, écran « Bravo ! » avec les étoiles, boutons Rejouer et Accueil ; Échap ou la maison quittent le jeu.
- [ ] Niveau 1 (17 lettres) seulement, jusqu'à une partie avec au moins 8 réussites du premier coup ; ensuite les 28 lettres.
- [ ] Le jeu marche hors connexion ; animations coupées si « réduire les animations » est actif.
## v0.4 — Illustrations maison (14/12/2026)
- [ ] Les 28 mots affichent une illustration au même style (contour foncé, pastille de couleur), grenade comprise ; plus aucun emoji Fluent.
- [ ] Les images restent nettes en grand écran et visibles en thème sombre.
- [ ] Crédits : plus de mention Fluent ; « illustrations dessinées pour Alif Ba ».
- [ ] Hors connexion, les illustrations s'affichent.

## v0.5 — Accueil enfant (14/12/2026)
Remplace : la grille des lettres de l'accueil (v0.1) devient « Mes lettres » ; le bouton cadeau, Installer et Crédits passent dans le coin des parents ; le jeu (v0.3) devient une tuile.
- [ ] L'accueil n'affiche que de grandes tuiles (Continuer, Mes lettres, une par jeu), sans texte à lire indispensable ; aucun défilement horizontal.
- [ ] Le haut-parleur jaune dit la consigne en français ; la Maison (en haut à gauche) ramène toujours à l'accueil et redit la consigne.
- [ ] « Continuer » montre et ouvre la première lettre pas encore écoutée, dans l'ordre d'apprentissage.
- [ ] « Mes lettres » : les 28 lettres sur un chemin, niveau 1 puis niveau 2 ; la prochaine brille ; les étoiles restent après rechargement.
- [ ] Fiche : grosse lettre (son au toucher), flèches lettre suivante / précédente et ← →, bouton chemin.
- [ ] Fiche : 3 mots-images par lettre ; on glisse du doigt (de droite à gauche) ou avec les flèches ; chaque image dit son mot quand elle arrive, un toucher le répète ; les points montrent l'image affichée.
- [ ] Coin des parents : un appui court ne fait rien, un appui de 2 s l'ouvre (anneau qui se remplit) ; il contient Nouveautés (v0.5), Installer, Crédits et l'aide.
- [ ] Hors connexion : les 56 nouvelles images s'affichent.
## v0.6 — Jeu « Ballons de syllabes » (14/12/2026)
- [ ] La tuile violette « Ballons de syllabes » de l'accueil lance une partie de 10 manches ; au retour, Continuer et le chemin sont à jour.
- [ ] À chaque manche, une syllabe est dite par la voix enregistrée ; le haut-parleur la répète ; le bon ballon porte toujours la syllabe entendue.
- [ ] Ballons d'au moins 80 px, couleur de la voyelle (rouge a, bleu i, vert ou, gris soukoun), qui montent sans fin ni chrono ; jamais l'alif.
- [ ] Mauvais ballon : gris, désactivé, syllabe répétée ; bon ballon : éclate, confettis, étoile vers le compteur.
- [ ] Niveau 1 : 17 lettres, 3 ballons ; après une partie avec au moins 8 réussites du premier coup : 28 lettres, 4 ballons avec soukoun.
- [ ] Écran « Bravo ! », Rejouer et Accueil ; Échap ou la maison quittent le jeu ; hors connexion, les syllabes sont entendues.

## v0.6.1 — Tout sur un écran (14/12/2026)
Règle permanente (Youssef) : aucun écran ne défile, ni en haut ni en bas.
- [ ] Accueil, Mes lettres, fiche d'une lettre, Écoute et touche (et écran Bravo), Ballons de syllabes, coin des parents, Nouveautés et Crédits tiennent entièrement dans l'écran, sans barre de défilement, à 360×640, 390×844, 844×390 (paysage), 768×1024, 1200×800 et 1366×650.
- [ ] Mes lettres : les 28 lettres sur une grille (4 colonnes debout, 7 en paysage), de droite à gauche ; les lettres du niveau 2 ont un anneau blanc ; la prochaine brille.
- [ ] Fiche en paysage : lettre à gauche, mots-images à droite.
- [ ] Nouveautés n'affiche que les 2 dernières versions (1 en paysage sur téléphone).
- [ ] Tout nouvel écran (nouveau jeu compris) respecte cette règle avant livraison.

## v0.6.2 — Écoute et touche avec images (14/12/2026)
- [ ] Chaque carte du jeu montre l'image du mot de sa lettre (rond blanc) au-dessus de la lettre.
- [ ] Toucher n'importe quelle carte dit le nom de sa lettre (voix enregistrée), bonne ou mauvaise.
- [ ] Les 3 cartes tiennent sans défilement, de 360×640 à l'ordinateur et en paysage.

## v0.6.3 — Aide de chaque jeu (14/12/2026)
Règle permanente (Youssef) : chaque jeu a son aide.
- [ ] Dans chaque jeu, à côté de la Maison, un bouton bleu « ? » ouvre une petite fenêtre : icône du jeu, titre, 3 consignes courtes numérotées en gros texte (17 px minimum), lues à voix haute.
- [ ] La fenêtre a un haut-parleur (relire) et un gros bouton vert ✓ (fermer) ; Échap ou un toucher hors de la fenêtre la ferme ; à la fermeture, le son de la manche est rejoué.
- [ ] La fenêtre s'ouvre toute seule au premier lancement de chaque jeu (clé alifba.aide_vue), plus ensuite.
- [ ] Pendant l'aide, les ballons s'arrêtent de monter.
- [ ] La fenêtre tient dans l'écran sans défilement aux 6 tailles de la v0.6.1.
- [ ] Tout nouveau jeu ajoute son entrée dans HELP (titre, icône de sa tuile, 3 consignes) et son bouton « ? ».

## v0.7 — Jeu « Construis le mot » (14/12/2026)
- [ ] La tuile rose « Construis le mot » lance une partie de 10 mots ; l'aide « ? » s'ouvre au premier lancement ; au retour, l'accueil est à jour.
- [ ] Image du mot en haut (un toucher redit le mot), cases de droite à gauche, lettres à glisser en bas (≥ 56 px).
- [ ] Niveau 1 : une case vide avec modèle en pointillé, aucune lettre en trop. Niveau 2 : mots de 2 lettres, ou 2 cases vides, 1 lettre en trop. Niveau 3 : mots de 3 lettres, 2 en trop dont une lettre sœur. Niveau 4 : lettres posées, glisser fatha/kasra/damma/soukoun (son de la syllabe).
- [ ] Lettre posée : forme liée (début/milieu/fin), son de la lettre. Mauvaise case : la lettre tremble et revient, sans croix.
- [ ] Mot fini : lecture syllabe par syllabe (en rouge), puis mot entier, image qui saute, étoile ; 8 réussites du premier coup débloquent le niveau suivant (alifba.mots_niveau, max 4).
- [ ] Écran Bravo, Rejouer, Accueil, Échap ; aucun défilement aux 6 tailles ; hors connexion OK.

## v0.8 — Arrose la lettre (14/12/2026)
- [ ] Tuile bleu-vert « Arrose la lettre » (pistolet à eau) sur l'accueil, sans défilement (3 colonnes en paysage) ; ouvre le jeu, aide auto au 1er lancement (entrée HELP am).
- [ ] La lettre est dite ; 3 fleurs fanées (4 au niveau 2) se balancent, jamais deux lettres de même forme ni de doublon.
- [ ] Toucher une fleur : le pistolet pivote vers elle et tire un jet ; vibration courte si l'appareil le permet.
- [ ] Bonne fleur : se redresse, colorée, sourit, confettis, étoile ; mauvaise : secoue la tête, la lettre est redite.
- [ ] 3 réussites du premier coup d'affilée : jet arc-en-ciel plus large.
- [ ] 10 manches puis Bravo (étoiles, Maison, Rejouer) ; niveau 2 si ≥ 8 du premier coup (clé alifba.arrose_niveau).
- [ ] Les fleurs s'arrêtent pendant l'aide ; aucun défilement aux 6 tailles ; mouvement coupé si « réduire les animations ».
## v0.9 — Voyelle magique
- [ ] Tuile rose « Voyelle magique » (#play5) sur l'accueil, sans défilement ; les autres tuiles sont toujours là.
- [ ] Jeu libre : toucher ou glisser une voyelle sur la lettre pose la voyelle (couleur de la voyelle), joue audio/syllabe_NN_{a,i,ou,soukoun}.mp3 et change la bouche.
- [ ] Flèches ‹ › et touches ← → changent de lettre (17 faciles, 27 au niveau 2 ; pas d'alif) ; toucher la lettre rejoue le son.
- [ ] Étoile sur la lettre après les 4 voyelles (clé alifba.voyelle_lettres).
- [ ] Défi : 10 manches, voix + haut-parleur jaune, bonne voyelle = saut + confettis + étoile, erreur = la voyelle revient et le son est redit ; étincelle après 3 réussites d'affilée ; Bravo, Rejouer, Maison.
- [ ] ≥ 8 réussites du premier coup = niveau 2 (soukoun + 11 lettres, clé alifba.voyelle_niveau).
- [ ] Aide « ? » (HELP.vm) ouverte seule au premier lancement ; Échap ferme le jeu.
- [ ] Aucun débordement aux 6 tailles de la v0.6.1, thème sombre lisible.

## v0.10 — La maison des lettres (15/12/2026)
- [ ] Tuile « La maison des lettres » (maison corail) sur l'accueil ; l'accueil tient toujours sans défilement aux 6 tailles.
- [ ] Une lettre est dite ; 3 maisons (4 au niveau 2), une lettre sur chaque porte, jamais deux lettres de forme proche ; le haut-parleur jaune répète.
- [ ] Toucher une maison (ou Entrée au clavier) : le bonhomme marche seul sur le chemin jusqu'à la porte.
- [ ] Bonne maison : la porte s'ouvre, le bonhomme entre, les fenêtres s'allument, confettis, étoile, image et mot de la lettre affichés et dits.
- [ ] Mauvaise maison : elle tremble et dit sa lettre, le bonhomme revient, la maison devient grise ; la lettre cherchée est redite.
- [ ] Progression en 10 petites maisons qui deviennent dorées ; écran Bravo (Rejouer, Accueil) ; ≥ 8 réussites du premier coup → niveau 2 (clé alifba.maisons_niveau).
- [ ] Bouton « ? » (aide ouverte seule au 1er lancement), Échap ou Maison quittent le jeu ; aucune maison coupée ni défilement aux 6 tailles.

## v0.11 — Parcours d'aventure, chapitre 1 (15/12/2026)
- [ ] 1er lancement : « Qui joue ? » (Amir, Iyed) ; puis carte du chapitre, bouton « Commencer ».
- [ ] Carte : 7 étapes + petit livre, étape du moment en corail avec halo, drapeau « À toi ! » et renard ; étapes réussies vertes avec étoiles ; à consolider jaunes ↻ ; futures en pointillé (toucher = message, pas d'ouverture).
- [ ] Continuer : étape suivante ; consolidation si réussite < 60 % ; révision si une lettre est « à revoir » (une fois par séance).
- [ ] Chaque étape enchaîne ses activités sans revenir au catalogue ; carte (retour au parcours), « ? » et haut-parleur toujours présents.
- [ ] Écran de réussite : prénom, message selon le résultat, 1 à 3 étoiles, « Ensuite : … », Continuer / Rejouer / Parcours ; page du petit livre à la fin du chapitre.
- [ ] Données construites : formes des lettres présentes dans dist (tools/build.py).
- [ ] Jeux libres via Jeux : fin « Bravo » et niveaux inchangés ; Maison revient à l'écran Jeux.
- [ ] Construis le mot : toucher une lettre la pose dans la première case vide.
- [ ] Profils séparés (alifba.p.<id>) ; anciennes étoiles « entendues » conservées, jamais converties en acquis.
- [ ] Coin des parents (appui 2 s sur Parents) : suivi, ajout d'un enfant, effacement en 2 touchers.
- [ ] Aucun défilement ni contenu coupé : 390×844, 844×390, 768×1024, 1280×800, 360×640, clair et sombre.

## v0.12 — Chapitre 2 « Le village des voyelles » (15/12/2026)
- [ ] Après le chapitre 1, Continuer ouvre le chapitre 2 et la carte montre ce chapitre ; flèches pour revoir le chapitre 1 ; chapitre 3 « Bientôt ».
- [ ] Clés de progression : chapitre 1 = "0".."6" (inchangées), chapitre 2 = "1.0".."1.5" ; pages du livre dans pgs.
- [ ] Démonstrations kasra / damma (lettre nue ← lettre voyellée, son de la syllabe) ; Ballons limités aux voyelles apprises ; Voyelle magique défi à 3 voyelles.
- [ ] Carte : le chemin s'arrête au petit livre quel que soit le nombre d'étapes.
- [ ] Jeux libres Ballons et Voyelle magique inchangés.

## v0.13 — Chapitre 3 « L'atelier des mots » + vérification des sons (15/12/2026)
- [ ] Chapitre 3 (clés "2.i") : ك ز, démo soukoun, Ballons a/soukoun, Voyelle magique défi 4 signes, Construis le mot كَلْب مَوْز, lecture ; chapitre 4 « Bientôt ».
- [ ] Parents > Vérifier les sons : 4 onglets de voyelle, toucher = écouter ; mode Signaler = barré rouge (clé alifba.sons_ko) ; sans débordement en 390×844, 844×390, 360×640.
- [ ] Une syllabe signalée retire sa lettre des démos et exercices notés qui l'utilisent.

## v0.14 — Trésors, « ? » partout, consignes vocales en option (15/12/2026)
- [ ] Barre du bas : Parcours, Jeux, Trésors, Parents ; tient en paysage (colonne) aux 5 tailles.
- [ ] Trésors : total d'étoiles, barre d'étapes par chapitre, pages du livre (fermées = livre gris), lettres : jaune ★ acquise, bleu entraînement, corail à revoir, blanc découverte ; toucher = nom de la lettre ; cibles ≥ 48 px.
- [ ] « ? » sur carte, Jeux, Mes lettres, fiche lettre, étape, réussite, Trésors et jeux : aide écrite + lue.
- [ ] Option parents consignes_auto (défaut non) : aucune consigne lue toute seule (accueil, Jeux, étape, Bravo, aide du 1er lancement) ; sons des lettres et aide « ? » toujours joués.

## v0.14.1 — Construis le mot : lettres en trop et correction animée (15/12/2026)
Remplace (v0.7) : « aucune lettre en trop » au niveau 1.
- [ ] Toujours des lettres en trop : 2 au niveau 1, 3 aux niveaux 2 et 3 (dont une lettre sœur au niveau 3) ; niveau 4 : les 4 voyelles.
- [ ] Lâcher une mauvaise lettre sur une case : la lettre tremble, la case tremble en rouge, la lettre retourne dans le plateau ; rien ne se place tout seul.
- [ ] Lâcher une lettre hors des cases : elle revient, sans compter d'erreur.
- [ ] Le plateau de lettres tient sans défilement aux 6 tailles.
## v0.15 — Tableau de bord parent (15/12/2026)
- [ ] Coin des parents > « Tableau de bord » ouvre une fenêtre au nom de l'enfant : lettres acquises x/N, minutes des 7 derniers jours, % réussi sans aide.
- [ ] Graphique des minutes par jour (7 barres, « auj. » en gras) ; toucher une barre affiche le jour et les minutes.
- [ ] Points faibles : lettres à revoir, confusions, syllabes ou mots difficiles (4 au plus) ; sinon « Aucun point faible repéré ».
- [ ] Lettres du parcours avec symbole ✓ • ↻ ○ et légende ; arabe en rtl, harakat lisibles.
- [ ] Le temps ne compte que si l'appli est visible et touchée dans la dernière minute (par tranches de 15 s, par profil).
- [ ] Aucun défilement ni contenu coupé (5 tailles × clair/sombre) ; ✕ et Échap ferment.

## v0.16 — Loto des sons (15/12/2026)
- [ ] Tuile « Loto des sons » dans Jeux ; aide « ? » ouverte seule au 1er lancement ; Maison ferme le jeu.
- [ ] Écran de choix : Facile / Moyen / Difficile × 10 niveaux ; niveaux fermés (cadenas) ; clé alifba.loto_prog {d:{u,s}}.
- [ ] Carton 3×3 (cases ≥ 80 px) : bon choix = jeton + son + étoile ; 2 erreurs = la bonne case clignote ; carton plein = « Loto ! ».
- [ ] 6/9 du premier coup ouvre le niveau suivant ; étoiles 3/2/1 (8, 6, moins) ; boutons fin Maison / Niveaux / Rejouer / Suivant.
- [ ] Les 30 niveaux donnent 9 cases distinctes avec son ; syllabes signalées (sons_ko) exclues.
- [ ] Sans défilement ni coupe : choix, jeu, fin en 360×640, 390×844, 844×390, 768×1024, 1280×800, 1366×650, clair et sombre.

## v0.17 — Défi du jour et récompenses (15/12/2026)
- [ ] Point rouge sur l'onglet Trésors tant que le défi du jour n'est pas réussi ; il disparaît après.
- [ ] Mes trésors > Défi du jour : Écoute et touche (5) puis Arrose la lettre (4) sur les lettres déjà vues (celles « à revoir » d'abord), puis écran Bravo avec « Nouvel autocollant ! ».
- [ ] Défi déjà réussi : le bouton devient vert « Défi réussi ! » et la voix dit de revenir demain.
- [ ] Une étape réussie pour la première fois donne un autocollant ; la rejouer n'en redonne pas.
- [ ] Flamme = jours de suite avec une activité (aujourd'hui ou hier compris) ; médailles grisées tant qu'elles ne sont pas gagnées ; toucher la rangée de médailles les lit.
- [ ] Onglets ب (lettres) / autocollant (album, le plus récent d'abord, touche = mot dit).
- [ ] Mes trésors sans défilement ni contenu coupé, onglet lettres et album (6 tailles, clair/sombre).
- [ ] Changer d'enfant ou effacer sa progression met à jour le point rouge et les récompenses.

## v0.18 — Coin des parents (15/12/2026)
- [ ] Toucher « Parents » ouvre « Réservé aux parents » : une multiplication et 4 réponses ; une mauvaise réponse fait trembler et change la question ; la bonne ouvre le coin.
- [ ] Plus d'appui long ni d'anneau sur le bouton Parents ; ✕ et Échap ferment la question.
- [ ] 4 onglets Suivi / Réglages / Enfants / À propos, sans défilement (5 tailles × clair/sombre) ; Suivi s'ouvre par défaut.
- [ ] Suivi : barres par chapitre, « À faire ensuite », série et récompenses, lettres acquises / à revoir / en entraînement / découvertes, bouton Tableau de bord (Échap le ferme sans fermer le coin).
- [ ] Réglages : consignes lues automatiquement (oui/non), Vérifier les sons. Enfants : changer, ajouter, effacer (double toucher).
- [ ] Aucun texte sélectionnable (appui long sur un texte, double clic), sauf le champ Prénom.

## v0.19 — Enregistrements Antura (15/12/2026)
- [ ] Les 29 mots listés comme enregistrés (9 de v0.2 + 20 de data/audio-antura.json) jouent leur fichier mot_*.mp3, sans synthèse, sur la fiche, dans Construis le mot et dans les lectures du parcours.
- [ ] Les 55 autres mots restent en synthèse (aucun fichier Antura exact) ; aucun n'est présenté comme enregistré.
- [ ] Changer vite de mot, de lettre ou d'écran : jamais deux sons en même temps, pas de voix de synthèse qui part après coup, aucune erreur console.
- [ ] Hors connexion après une première ouverture : les 29 mots enregistrés sont joués depuis le cache.
- [ ] tools/build.py échoue si un fichier audio référencé manque.
## v0.20 — Memory des lettres (15/12/2026)
- [ ] Jeux > Memory : écran de choix Facile / Moyen / Difficile avec « Niveau n / 10 » ; Maison revient à Jeux.
- [ ] Paires lettre / image du mot ; chaque carte retournée dit la lettre ou le mot ; paire trouvée = cartes vertes, étoile, mot dit ; erreur = les 2 cartes tremblent puis se retournent.
- [ ] Niveaux (alifba.memory_prog) : Facile 2→6 paires (lettres niveau 1), Moyen 3→6 (toutes), Difficile 4→8 avec lettres sœurs ; 2 étoiles ou plus ouvrent le niveau suivant (bouton flèche verte).
- [ ] Aide « ? » au premier lancement, Réécouter = dernière carte ; Échap : jeu → choix → Jeux.
- [ ] 16 cartes sans défilement ni carte < 80 px : 360×640, 390×844, 844×390, 768×1024, 1200×800, 1366×650, clair et sombre.

## v0.21 — Jeu « Chasse aux points » (15/12/2026)
- [ ] Jeux > tuile verte « Chasse aux points » : écran de choix Facile / Moyen / Difficile + 10 niveaux (cadenas grisés, prochain niveau qui pulse, étoiles gagnées) ; aide « ? » à la 1re ouverture.
- [ ] Une manche : grande lettre sans ses points + « ? », la lettre est dite (haut-parleur = réécouter) ; bonne lettre : les points se posent, confettis, étoile, mot-image dit ; mauvaise : son de la lettre touchée, elle tremble puis se grise, la consigne est redite.
- [ ] Facile 8 manches, lettres isolées, choix = la famille (ب ت ث puis ج ح خ, د ذ…) ; Moyen 10 manches + 1 intruse, début de mot dès le niveau 6 ; Difficile : début/milieu/fin (tatweel), ب ت ث ن ي ensemble, 4 choix en 2×2.
- [ ] Fin : étoiles 3/2/1 à 90/75/60 % du premier coup (sinon « Encore un essai ! ») ; boutons Maison, Niveaux, Rejouer, Suivant ; niveau suivant ouvert seulement si ≥ 1 étoile ; difficulté suivante ouverte après le niveau 6 réussi (clé alifba.points_prog).
- [ ] Sans défilement ni contenu coupé, choix ≥ 80 px : 360×640, 390×844, 844×390, 768×1024, 1200×800, 1366×650, clair et sombre.
## v0.22 — Jeu « Vrai ou faux » (15/12/2026)
- [ ] Jeux > tuile « Vrai ou faux » (indigo) : aide « ? » vocale+écrite au premier lancement, puis choix Facile / Moyen / Difficile (1, 2, 3 étoiles, niveau n/10, 10 points), sans débordement aux 6 tailles × clair/sombre.
- [ ] Partie de 8 manches : lettre (ou syllabe) affichée, son dit (haut-parleur ou carte = réécouter) ; boutons vert ✓ / rouge ✗ ≥ 80 px ; moitié vrai, moitié faux.
- [ ] Après la réponse : bonne = cadre vert, confettis, étoile ; mauvaise = carte qui tremble ; le bon bouton pulse, phrase écrite, puis la lettre affichée est redite.
- [ ] Facile = lettres de familles différentes (pool 4 → 22 lettres) ; Moyen = 80 % lettres sœurs (12 → 28) ; Difficile = syllabes a/i (niv. 1-3), +ou (4-6), +soukoun (7-10), sons signalés exclus.
- [ ] 6/8 du premier coup = niveau suivant, mémorisé par profil (alifba.vf_nv.<profil>) ; sinon « Encore un essai ! » ; Rejouer relance le niveau courant ; Maison / Échap revient à Jeux.
- [ ] Les 7 autres jeux s'ouvrent et se ferment toujours depuis Jeux.
- [ ] Chaque <section class="ov"> est fermée (autant de <section que de </section>) : Loto, Chasse aux points, Memory et Vrai ou faux s'ouvrent depuis Jeux.

## v0.23 — Échap dans les jeux (15/12/2026)
- [ ] Échap dans un jeu libre (ou sur un écran de choix de niveau) ramène à Jeux ; Échap sur Jeux ramène au parcours ; Memory : jeu → choix → Jeux.
## v0.24 — Jeu « Lettres qui tombent » (15/12/2026)
- [ ] Jeux : tuile verte « Lettres qui tombent » ; la grille tient sans défilement (6 tailles, clair/sombre).
- [ ] Le jeu s'ouvre sur le choix Facile / Moyen / Difficile et 10 niveaux ; seuls les niveaux ouverts sont touchables (cadenas sinon), avec les étoiles gagnées.
- [ ] Une partie = 10 manches ; la voix dit la lettre ; 2 à 4 fruits (≥ 80 px) tombent ; la bonne lettre part du haut ; un fruit qui touche l'herbe repart du haut (pas d'échec).
- [ ] Bon fruit : il vole dans le panier du renard, son joyeux, étoile ; mauvais : il tremble et la lettre est redite.
- [ ] Difficile niveaux 4 à 10 : 1 puis 2 lettres sœurs (ب ت ث ن ي…) parmi les fruits ; ailleurs jamais deux lettres de même forme.
- [ ] 8 réussites du premier coup ouvrent le niveau suivant (niveau 10 → difficulté suivante) ; Bravo : Maison, Niveaux, Rejouer, Suivant (si ouvert), tient en 360 px.
- [ ] Maison, Réécouter, « ? » (ouvert seul la 1re fois, met la chute en pause) ; Échap : partie → choix des niveaux → Jeux.


## v0.25 — Prononciation arabe des consignes (15/12/2026)
- [ ] Consigne vocale activée, étape « Le petit trait » : « Voici le petit trait » (voix française) puis فَتْحَة (voix arabe enregistrée, ح audible) puis la suite en français, sans chevauchement ni long blanc.
- [ ] Idem kasra (كَسْرَة), damma (ضَمَّة : ض emphatique, م doublé), soukoun (سُكُون).
- [ ] Quitter l'étape pendant la consigne : plus aucun son. Toucher la consigne écrite : elle repart du début.
- [ ] Le texte écrit affiche « fatha », « kasra »… jamais de [[ ]].
- [ ] Parents > Vérifier les sons > Termes : 33 boutons (28 lettres + 5 signes) sans défilement ; ح (ḥā’) et ه (hā’) bien distincts ; شَدَّة avec د doublé ; « Signaler » remplace le fichier par la synthèse arabe.
- [ ] Mode avion après une première visite : les termes arabes sont joués.
## v0.26 — 3 difficultés × 10 niveaux pour 5 jeux (15/12/2026)
- [ ] Jeux > Écoute et touche, Ballons, Arrose, Maison, et Voyelle magique > Défi : l'écran « niveaux » s'ouvre (icône du jeu, Facile/Moyen/Difficile, 10 niveaux, cadenas, étoiles, gros bouton « Jouer · niveau N », Maison, « ? »).
- [ ] Facile 3 choix ; Moyen 4 choix (Écoute et touche en 2×2 en portrait) ; Difficile : lettre sœur parmi les choix, Écoute et touche sans images, fleurs plus rapides, ballons lettre+voyelle mélangées aux couleurs neutres, voyelles grises dans le Défi.
- [ ] Fin : message « Niveau N réussi ! Le niveau N+1 t'attend. » (≥ 6/10 du premier coup, étoiles 3/2/1 à 90/70/60 %) ou « Encore un essai pour le niveau N ! » ; Rejouer lance le niveau proposé ; après le niveau 10 on passe à la difficulté suivante.
- [ ] Progression séparée par profil (clé alifba.niv.<profil>.<jeu>) ; aide « ? » à la 1re partie lancée.
- [ ] Parcours : les étapes qui utilisent ces jeux n'affichent pas l'écran des niveaux et se jouent comme avant.
- [ ] Sans défilement ni contenu coupé : 360×640, 390×844, 844×390, 768×1024, 1280×800, clair et sombre.

## v0.26.1 — Son de ت (15/12/2026)
- [ ] Partout où la lettre ت est dite (fiche, Écoute et touche, Chasse aux points, Maison, Arrose, Loto, Memory, consignes), on entend « tâ' » (voix de l'appareil), jamais « kâf » ; aucun appel à audio/lettre_03.mp3.
- [ ] tools/build.py accepte un terme du lexique sans fichier (audio null) ; les autres fichiers manquants font toujours échouer le build.

## v0.27 Touche Retour et version
- [ ] Retour (history.back) dans un jeu, l'écran des niveaux, la fiche lettre, Jeux, Trésors, une étape, l'aide, le coin des parents : revient à l'écran d'avant, comme Échap.
- [ ] Retour sur l'écran principal (carte) : quitte / page précédente du navigateur.
- [ ] « vX.Y » visible à côté du titre, aucun débordement aux 6 tailles.

## v0.28 — écran de niveaux unique (15/12/2026)
- [ ] Loto, Memory, Chasse aux points, Vrai ou faux, Lettres qui tombent : la tuile ouvre l'écran commun (Facile/Moyen/Difficile, 10 niveaux, cadenas, étoiles, « Jouer · niveau N ») ; leur ancien écran de choix n'apparaît plus.
- [ ] Progression existante conservée (clés loto_prog, tombent_prog/tombent_best, memory_prog, points_prog, vf_nv.<profil>) ; difficultés encore fermées grisées (Lettres qui tombent, Chasse aux points).
- [ ] Fin de partie : « Choisir un niveau » (Loto, Lettres qui tombent, Chasse aux points) et Retour/Niveaux (Memory) ouvrent l'écran commun ; Échap ferme l'écran puis revient à Jeux.
- [ ] Sans défilement ni contenu coupé : 360×640, 390×844, 844×390, 768×1024, 1280×800, clair et sombre.

## v0.28.3 — ث sans « k » (15/12/2026)
- [ ] Aucun fichier Antura de ث (lettre_04, syllabe_04_*) n'est joué : nom et lexique L4 en synthèse ; Ballons, Voyelle magique, Loto, Vrai ou faux, Vérifier les sons ne proposent pas ث avec voyelle.
- [ ] ت : nom en synthèse (v0.26.1), syllabes تَ تِ تُ تْ de nouveau jouées et proposées dans les jeux.

## v0.28.2 — Voyelle magique ouverte par l'écran des niveaux (15/12/2026)
- [ ] Tuile Voyelle magique : écran des niveaux + bouton « Jouer librement avec les voyelles » ; Jouer lance le Défi au niveau choisi ; le bouton libre ouvre le jeu libre ; Défi (dans le jeu libre) rouvre l'écran des niveaux.

## v0.31 — Pêche aux lettres, Train des formes, Chanson de l'alphabet (15/12/2026)
- [ ] Tuiles dans Jeux ; écran de niveaux #lv ; Maison, Réécouter (haut-parleur), « ? » ; Échap/Retour ramènent à Jeux.
- [ ] Partie complète des 3 jeux (Facile et Difficile) sans défilement ni débordement à 390×844, 844×390, 1024×768 ; fin = étoiles + niveau suivant.
- [ ] Les 12 autres jeux s'ouvrent toujours.

## v0.32 — Train des formes par position, poissons paysage (15/12/2026)
- [ ] Train Facile = wagon différent ; Moyen = toucher la lettre du début/milieu/fin ; Difficile = lettre allumée + 3 boutons ; panneau de fin invisible pendant la partie ; poissons ≥ 80 px en 844×390.
## v0.33 — Construis le mot : 3 difficultés × 10 niveaux (15/12/2026)
Remplace (v0.7) : le niveau 1-4 automatique (alifba.mots_niveau) ; la tuile ouvre l'écran de choix commun.
- [ ] La tuile ouvre l'écran de niveaux (Facile/Moyen/Difficile, 10 niveaux) ; Jouer lance le niveau choisi ; aide au premier Jouer.
- [ ] Facile 1-5 : 1 case vide (pointillé en 1-3, 2 puis 3 lettres en trop) ; 6-10 : 2 cases vides, 3 en trop, lettre sœur dès 9.
- [ ] Moyen 1-5 : mot de 3 lettres entier ; 6-10 : mots de 4 lettres ; lettres sœurs dès Moyen 3 et 8.
- [ ] Difficile 1-3 : voyelles seules ; 4-7 : lettres puis voyelles sur le même mot ; 8-10 : haut-parleur jaune au lieu de l'image (dictée), l'image apparaît à la fin.
- [ ] Fin : message de niveau dans Bravo, étoiles par niveau (≥ 6/10 du premier coup), Rejouer lance le niveau suivant ; mode histoire inchangé.

## v0.35 — Pêche aux lettres : poissons et canne (15/12/2026)
- [ ] Poissons reconnaissables (queue, œil), lettre jamais inversée ; bonne réponse : la ligne accroche et remonte le poisson ; mauvaise : poisson grisé, partie continue ; ≥ 80 px, sans défilement (390×844, 844×390).

## v0.38 — Pêche : décor, mouvement, hameçon (15/12/2026)
- [ ] Poissons plus bas, en mouvement continu sur toute la largeur ; ligne avec hameçon qui accroche et remonte le poisson ; décor sans défilement ni coupure à 390×844 et 844×390 (5 poissons) ; ≥ 80 px.
## v0.39 — Jeu « Sons longs » (15/12/2026)
- [ ] Jeux > tuile « Sons longs » (violette) : « ? » au premier lancement, puis choix Facile / Moyen / Difficile, 10 niveaux, sans débordement aux 6 tailles × clair/sombre.
- [ ] Facile = voyelles longues (2 puis 3 choix), Moyen = tanwin, Difficile = hamza puis ة ; cartes ≥ 80 px ; mauvaise carte = secousse + réécoute, bonne = explication courte.
- [ ] Niveau réussi dès 6/8 du premier coup ; niveau suivant débloqué ; Échap/maison → Jeux.
- [ ] Parents > Vérifier les sons > À contrôler : écoute (synthèse) et signalement ; les autres onglets inchangés.
- [ ] Autres jeux ouverts/fermés sans erreur, nombre de <section et </section> égal.

## v0.40 — Pêche : hameçon dans la bouche, synchro (15/12/2026)
- [ ] Bon poisson : il s'arrête, l'hameçon est à sa bouche (poisson tourné à droite comme à gauche), la ligne et le poisson remontent ensemble vers le bateau ; lettre jamais inversée.
## v0.41 — Course du chameau, Labyrinthe alphabet
- [ ] Jeux : tuiles « Course du chameau » et « Labyrinthe alphabet » → écran de niveaux #lv, 3 difficultés × 10 niveaux, étoiles, déblocage.
- [ ] Course : lettre (Facile), syllabe (Moyen/Difficile) ; bonne carte = le chameau avance, mauvaise = grise ; rival gris dès Moyen ; fin Bravo.
- [ ] Labyrinthe : cases qui brillent = touchables ; lettre suivante dans l'ordre de l'alphabet ; Difficile sans lettre affichée (audio) ; fin Bravo.
- [ ] Aucun défilement, rien de coupé (390×844, 360×640, 844×390, 1200×800, clair/sombre) ; cases ≥ 48 px ; « ? », Maison, Réécouter.

## v0.43 — Mot mystère
- [ ] Tuile « Mot mystère » → #lv, 3×10 niveaux, étoiles, déblocage ; « ? », Maison, Réécouter (dit le mot).
- [ ] Facile/Moyen : image + 1 trou ; Difficile : 2 trous, sans image, la 2e lettre se choisit après la 1re ; mot complet dit à la fin.
- [ ] Aucun défilement (390×844, 844×390, 1200×800, clair/sombre) ; choix ≥ 48 px.

- v0.44 : renard expressif (#mas, coin bas-gauche, MutationObserver sur yes/ok/no/shk, MG = ids des sections de jeux + lv). Vérifier qu il ne masque aucun bouton.

## v0.48 — Parcours candy, branches bonus, guide
- Accueil : étapes numérotées brillantes, étoiles sous les étapes réussies, « À toi ! » sur l'étape en cours, aucun défilement (5 tailles, clair/sombre).
- Satellites bonus : verrouillés (cadenas) tant que l'étape voisine n'est pas réussie, puis ouvrent le jeu ; toucher un verrouillé = renard dit pourquoi.
- Guide (carte en haut) : 4 univers, 20 jeux, ouvrent le bon jeu ; Échap/Maison reviennent au parcours.
- Étapes, progression, Continuer, Jeux, Trésors inchangés.
- v0.47 : renard dans une bande réservée (bas en portrait, côté gauche si largeur ≥ hauteur), bouton qui clique le « ? » de la section visible. Test chevauchement : tous les .tile de #jx x 3 tailles.

## v0.49 — Mise à jour automatique
- Nouvelle version déployée : l'app ouverte se recharge une seule fois, sans boucle ; première installation sans rechargement ; hors connexion sans erreur.
- v0.50 : jeux plein écran, renard flottant (place() choisit coin/bord au moins recouvert, déplaçable au doigt, toucher = aide). Test : sec plein écran + zéro recouvrement, 19 jeux × 3 tailles.

## v0.51 — Écran d'ouverture renard
- Dure 1,1 à 3 s puis disparaît ; ne bloque jamais l'accès ; absent au retour au premier plan ; 5 tailles sans défilement.

## v0.52 — Service worker sans cache HTTP
- Hors connexion : l'app s'ouvre encore ; en ligne : la page vient du réseau ; aucune erreur console.

## v0.54 — Mise à jour au démarrage seulement
- Aucun écran du renard ni rechargement après 6 s d'utilisation ou au retour au premier plan.

## v0.55 — Aventure des jeux (mondes)
- Après les 4 chapitres de leçons, flèche > : 30 pages. Un niveau s'ouvre seulement avec 3 étoiles au précédent ; toucher un niveau ouvert lance le jeu à la bonne difficulté et au bon niveau ; étoiles relues dans la progression de chaque jeu (rien de dupliqué).
- Aucun défilement, 5 tailles clair/sombre ; leçons et bonus inchangés.
- v0.56 : renard = bouton d aide (« ? » masqués), zone réservée par padding sur .ov (body.mas-ov), accueil = emplacement du « ? ». Éléments position:absolute (ex. #zt) à décaler à la main. Test t7 : 20 tuiles x 3 tailles.
- v0.57 : micro du renard (menu « Parle-moi », SpeechRecognition fr-FR, commandes aide/répète/range-toi, repli sans pénalité, réglage Parents > Micro). Test t15 : sans SR, aide, répète, inconnu, refusé, silence.
- v0.58 : renard somnolent (état zz) après 15 s sans toucher puis offre d aide 12 s plus tard ; offre après 2 erreurs de suite ; menu Accueil. Test t16/t17.
- v0.59 : menu renard = Parle-moi/Répète/Consignes/Accueil/Fermer (plus de « Me ranger »), micro avec bulle d aide + Arrêter. Test t18.

## v0.60 — Serpentin + renard commun
- Carte des mondes : 9 points en serpentin portrait et paysage, aucun chevauchement ni défilement ; renard animé sur le niveau en cours.

## v0.60 — Carte unique
- #map défile en interne (pas la page) ; ouvre centrée sur le niveau en cours ; 291 points ; titre de zone qui suit ; toucher une leçon, un niveau, un livre, un coffre ; Continuer = prochaine leçon puis prochain niveau de jeu.
- Verrous : niveau de jeu = 3 étoiles au précédent ; leçons inchangées.
- v0.61 : messages (zones aria-live hors *st) et consignes en bulle BD du renard (#masb .up/.rt/.lf, #hp ol). Seules les zones aria-live sont captées (vfm, slm) : vérifier les autres jeux. Test t19.

## v0.62 — Carte : défilement, univers
- #map a overflow-y:auto (vérifier le style calculé) et défile à la molette/au doigt ; s'ouvre centrée sur le niveau en cours (ou en bas si rien).
- 10 univers distincts, couleurs d2/d3 décalées ; pas de défilement de la page.
- v0.63 : questions des jeux X (.xqc textes simples) dites par le renard en bulle ; consignes vocales jamais auto (CA() = false, option parents retirée, sayC pour les automatismes). Test t21.
- v0.64 : menu du renard dynamique (build() lit les boutons visibles .rb[aria-label], .row button, #nav, #cont, #gdb, #prof), taille S=clamp(72,22 pourcent du min(W,H),128), zone --mz, menu en bulle BD (anchor(), classes up/dn/rt/lf). Tests t22 (accueil/jeu) + t7.

## v0.65 — Carte jeu à carte, 570 niveaux
- Carte : 621 points, défilement interne, ouverture sur le niveau en cours, portails + bannières, décor par univers, animations (coupées si mouvement réduit).
- Étoiles : 3 = 100 %, 2 ≥ 80 %, 1 ≥ 60 % (lvEnd, kEnd, vf, sl, chute…).
- Jeu lancé depuis la carte : fond = univers (body[data-uni]) ; lancé depuis Jeux : fond normal.
- v0.66 : dans les jeux le bouton Accueil est masqué (menu du renard : Répète, Consignes, Parle-moi, Accueil) ; offre d'aide seulement après 6 erreurs de suite ; Lettres qui tombent : panier au-dessus de la zone du renard (aucun recouvrement, 20 jeux × 3 tailles).
- v0.67 : renard même place/taille partout (centre bas, 88 px) ; accueil : au milieu de la barre du menu (portrait), Continuer dans son menu + ▶ ; jeux : bande réservée en bas aussi en paysage (20 jeux × 3 tailles, aucun recouvrement).
- v0.68 : menu du renard adapté : accueil = Continuer/Guide/Changer d'enfant/Consignes ; page Jeux = Consignes + Retour au parcours ; en jeu = Répète/Consignes/Parle-moi/Accueil.

## v0.69 — Style premium
- Liste Jeux : 20 tuiles icône + nom lisibles (portrait), colonne en paysage bas.
- Carte : défilement interne intact (mp.js bad 0), bords fondus.
- v0.70 : boutons maison/retour des écrans masqués (.mas-dup) quand le renard est visible ; le retour est dans le menu du renard (Accueil, Retour au parcours/aux jeux/aux niveaux) ; boutons visibles si renard désactivé.

## v0.73 — Séries chiffres (xn) et corps humain (xq) (16/12/2026)
- [ ] Jeux > onglet Monde : tuiles « Les chiffres » et « Le chameau dit », écran de niveaux 3 × 10, aide « ? » ouverte au 1er lancement.
- [ ] Chiffres : Facile écoute→chiffre ; Moyen compter ronds/barres (barre = 10) ; Difficile chiffre→quantité ; niveaux 1 à 10 de 0 jusqu'à 100 ; cartes ≥ 80 px.
- [ ] Corps : Facile image, Moyen mot arabe, Difficile bonhomme (une partie, puis deux à la suite dès le niveau 6) ; bonne zone verte, mauvaise zone rouge.
- [ ] Aucun défilement (390×844, 360×640, 844×390, 1200×800), console sans erreur ; partie complète → Bravo, étoiles, niveau suivant.
- [ ] Carte : 21 jeux par monde (630 niveaux), Les chiffres = jeu 20, Le chameau dit = jeu 21 ; les mondes suivants s'ouvrent après le 21e jeu.
- [ ] Parents > Vérifier les sons : chiffres et mots du corps listés « synthèse », signalables.

## v0.74 — Option chiffres (16/12/2026)
- [ ] Coin des parents > Réglages > Chiffres : « Chiffres arabes : 1 2 3 » (défaut) ou « Chiffres arabes orientaux : ١ ٢ ٣ » ; le choix change l'affichage dans Les chiffres (cartes, grand chiffre, message) sans défilement.

## v0.76 — Renommage (16/12/2026)
- [ ] Le jeu du corps s'appelle « Le renard dit » (tuile, niveaux, aide, question) ; plus aucune mention « chameau dit ».

## v0.78 — Anti-répétition (16/12/2026)
- [ ] Dans chaque jeu, jamais deux manches de suite sur la même lettre/mot/question ; une nouvelle partie ne commence pas par la même lettre que la précédente (Labyrinthe : chemin ordonné, inchangé).

## v0.79 — Les couleurs (xk), Les jours (xj), La famille (xf) (16/12/2026)
- [ ] Jeux > Monde : 5 tuiles ; chaque jeu ouvre l'écran de niveaux 3 × 10, aide « ? » au 1er lancement, fin de partie, Niveau suivant.
- [ ] Facile : écoute → touche (pastille / jour / image) ; Moyen : visuel → mot arabe (jours : avant/après) ; Difficile : lecture sans audio auto, 2 éléments à la suite dès le niveau 6 (jours : jour qui manque).
- [ ] Carte : 24 jeux par monde (xk, xj, xf en fin de monde).
- [ ] Parents > Vérifier les sons : entrées K*, J*, F* (synthèse arabe).
- [ ] 360×640, 390×700, 844×390 : rien de coupé, pas de défilement, cibles ≥ 48 px (testé Playwright, parties complètes 390 px).

- v0.80 : pas de ▶ vert sur le renard à l'accueil ; Continuer reste 1er du menu.
- v0.80 (suite) : renard 104 px (84 px si hauteur < 500) ; bulles et menu choisissent côté/au-dessus selon le moins de recouvrement ; labyrinthe paysage recalé ; 22 jeux × 3 tailles sans recouvrement.

## v0.91 — Histoires (xh) (16/12/2026)
- [ ] Onglet « Histoires » (📖) dans Jeux : tuile → écran de niveaux 3 × 10, aide « ? » au 1er lancement.
- [ ] Page d'histoire : prénom du profil, lecture vocale automatique (voix française), bouton Suite ; Facile = décision, Moyen = + question, Difficile = + remettre dans l'ordre ; mauvaise réponse = réaction drôle puis réessayer.
- [ ] Fin : étoiles sur les questions seulement ; carte : 25 jeux par monde.
- [ ] 360×640, 390×700, 844×390 : aucun défilement, bulle du renard ne cache pas les réponses.

## v0.93 — Histoires en arabe (bibliothèque, remplace le jeu v0.91) (16/12/2026)
- [ ] Jeux > onglet Histoires > tuile : bibliothèque de 20 histoires (8 par page, ‹ ›), ✓ sur les histoires terminées.
- [ ] Histoire : une page, 4 phrases en arabe vocalisé ; mot touché = entendu ; image = phrase entendue ; haut-parleur = toute l'histoire (phrase surlignée) ; jamais de lecture automatique.
- [ ] « مَاذَا أَفْعَلُ؟ » : choix, mauvaise réponse = réaction drôle et réessai, bonne = confettis + « تَمَّتِ القِصَّة ✓ » → retour bibliothèque.
- [ ] Plus de niveaux, d'étoiles ni de carte pour les histoires ; xh retiré de AVG0 (24 jeux par monde).
- [ ] 360×640, 390×700, 844×390 : aucun défilement ; Retour/Échap : choix → histoire → bibliothèque → Jeux.


## v1.5 — bibliothèque de mots
- [ ] Chaque fiche lettre montre ≥ 10 mots-images ; chaque image représente le mot ; le son se lit (synthèse).
- [ ] Dans Écoute et touche, Memory, Loto, Maison : le mot-image change à chaque manche, sans répétition avant d'avoir tout vu.

## v1.12 — Mots croisés
- [ ] Tuile « Mots croisés » (Jeux > Malin) → #lv, 3×10 niveaux, étoiles, déblocage ; « ? », Maison, Réécouter (dit le mot sélectionné).
- [ ] Grille : case vide + lettre du bas = rempli ; mauvaise lettre = tremble, « Essaie encore » ; image = dit le mot et surligne ; 3 grilles puis Bravo.
- [ ] Parcours : le jeu est le 25e niveau de chacun des 30 mondes ; progression existante inchangée.
- [ ] Aucun défilement (360×640, 390×800, 844×390, 1200×800) ; lettres du bas ≥ 48 px.
- v1.15 : bulle #masb ovale BD ; contrôler textes court/long/arabe à 320/360/412 px (aucun texte coupé, pointe sans trait de jonction) ; le menu #masm garde son style.
- v1.16 : pointe de #masb collée au contour (zoom x3 à 320 px), --tx borné à 30–70 % de la largeur, classe .fl si le renard est à gauche.

## v1.18 — Mots croisés carrés
- [ ] Grille carrée avec cases noires : 4×4 Facile, 5×5 Moyen, 6×6 Difficile ; aucun défilement (360×640, 390×800, 844×390) ; une case vide se touche puis la lettre du bas.
- v1.19 : Vrai ou faux sans bouton volume ; toucher la lettre (#vfc) rejoue le son ; « Répète » du renard fonctionne.
- v1.21 : Vrai ou faux affiche un mot + image commençant par la lettre (mWord) ; toucher la carte rejoue le son ; pas de débordement 390/844.

## v1.35 — Page Jeux en boucle (16/12/2026)
- [ ] Sur Lettres, glisser le doigt vers la droite amène sur Histoires ; sur Histoires, glisser vers la gauche ramène sur Lettres (petite animation, pastille mise à jour).
- [ ] Entre deux catégories du milieu, le glisser habituel marche comme avant ; un petit geste ou un défilement vertical ne change rien.


## v1.36 — Ambiance cartoon et bonnes réponses (18/12/2026)

- [x] 26 jeux ouverts à 360×640, 390×844, 844×390 et 1200×800 sans débordement horizontal (104 ouvertures).
- [x] Sept réactions et dix boucles musicales décodées par Chromium.
- [x] Erreur puis réessai correct : réaction avant la réponse pédagogique ; réponse entièrement lue.
- [x] Halo émeraude/doré, coche et expression du renard synchronisée au son réel.
- [x] Musique maintenue à faible niveau sous la pédagogie, puis remontée douce ; dix univers sélectionnables.
- [x] Volumes/activation séparés persistés, mode sonore précédent disponible.
- [x] Réduction des animations respectée, ressources d'ambiance précachées, rechargement hors connexion.
- [x] Partie complète (10 manches, 3 étoiles), sortie pendant une réaction, réussite dans Voyelle magique, attente sans demande d’aide, progrès conservés après retour aux sons précédents.
- [x] Réessai rapide : ancien rappel annulé, nouvelle réaction entièrement lue, un seul lancement pédagogique.
- [x] Aucune erreur JavaScript dans ces tests.
- [ ] Écoute subjective et réglage éventuel des volumes sur téléphone physique (Android/iOS).

Tests reproductibles : `tools/test_audio.py` et `tools/test_audio_edges.py`, `tools/test_audio_rapid.py` (Playwright, Chromium). Les coches décrivent cette couverture ; elles ne certifient pas un parcours exhaustif des trente mondes sur chaque appareil.


## v1.38 — Profils et premier démarrage (web)
- Installation neuve : aucun profil fictif, choix du nombre d’enfants puis nom, âge et portrait.
- Vérifier les 16 portraits, la galerie, le cadrage par glissement et le zoom.
- Vérifier le refus d’un prénom vide et le retour sans perte de saisie.
- Choisir un enfant, recharger : reprise de ce profil sans nouvel assistant.
- Toucher le prénom : calcul parental obligatoire ; annuler ou se tromper conserve l’enfant courant.
- Après validation : changement, modification et ajout de plusieurs enfants.
- Les anciens identifiants et progressions restent intacts après complément des profils.
- L’APK Android reste en v1.37.

Test automatisé : `python3 tools/build.py` puis `CHROMIUM_PATH=/chemin/chromium python3 tools/test_family.py`.


## v1.39 — Portrait et sexe
- Toucher le portrait ouvre la galerie, dans la création et la modification des profils, y compris avec une photo personnelle.
- Sous le portrait, ♀ Fille / ♂ Garçon actualise le portrait proposé et filtre les huit avatars correspondants.
- Le choix et le portrait sont conservés après enregistrement et rechargement.
- Changer le sexe ne supprime pas une photo personnelle ; ouvrir puis quitter la galerie la conserve également.

- Accueil : aucune icône de carte en haut ; le guide reste disponible depuis le menu du renard.


## v1.40 — Mes étoiles
- Toucher le compteur : fenêtre flottante C, fond visible, défilement interne et scores du profil courant.
- Totaux leçons et jeux identiques au compteur ; ne pas ajouter les boss et bonus une deuxième fois.
- Déplier chaque monde pour voir tous ses jeux.
- Croix, clic extérieur et Retour/Échap ferment uniquement la fenêtre et rendent le focus à l’étoile.
- Vérifier le logo, les formats téléphone/paysage/tablette et la disponibilité hors connexion des nouveaux fichiers.


## v1.41 — Charte graphique et logo
- Mes étoiles : vérifier les étoiles SVG communes, les reliefs et les cartes en modes clair/sombre et sur téléphone.
- Aucun numéro affiché à côté du logo.
- Cliquer plusieurs fois : logo latin → version courante → logo arabe → logo latin.
- Vérifier les touches Entrée/Espace, la réduction des animations et les trois faces hors connexion.

## v1.42 — Illustrations des mots

- Vérifier les 280 associations mots/images, les termes ambigus et les 18 atlas.
- Vérifier les images dynamiques, les textes alternatifs, les logos et les photos.
- En cas d’échec de chargement, le SVG original doit rester visible.
- Rejouer les jeux, les profils et le rechargement hors connexion.
- Vérifier les 28 tuiles d’activités et les 10 gardiens, ainsi que leurs miniatures dans la carte et Mes étoiles.
