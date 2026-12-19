# État de reprise

v1.42 (19/12) : 280 illustrations de mots et 38 vignettes d’activités/gardiens redessinées dans le style cartoon validé. Atlas WebP sans perte dans public/illustrations/ et public/game-thumbnails/. Les attributs src, SVG de repli, libellés, sons et progressions sont conservés. Les miniatures clonées dans la carte et Mes étoiles adoptent aussi les nouveaux visuels. Voir docs/style/CHARTE_ILLUSTRATIONS.md et sa référence visuelle ; l’emplacement du master prompt reste à fournir pour y rattacher la charte. Vérifications : tools/test_illustrations.py, tools/test_audio.py, tools/test_family.py et tools/test_stars.py.

v1.37 : sources Android dans android/, APK signé dans downloads/android/. Double appui renard = arabe, aucun démarrage automatique d’aide ; étoile commune flyStar depuis la bonne réponse. Icône adaptée avec texte, logo intérieur inchangé. Voir docs/android-v1.37.md et android/README.md.

v1.36 (18/12) : ambiance cartoon isolée dans public/game-audio.js + CSS ; voix Renard Cartoon 7, musique originale dix univers, ducking pédagogique et halo de succès commun. Réglages alifba.audio.v1, secours ?audio=legacy. Voir docs/audio-v1.36.md pour le fonctionnement et le retour arrière.

v1.35 (16/12) : page Jeux en boucle (#jpg, bloc « v1.30 » : touchstart/touchend aux bords, wrap() saute sans snap + animation jwl/jwr). Testé Playwright 390 px (événements tactiles CDP) ; défilement natif non simulable en headless, à vérifier sur téléphone.

v1.5 (16/12) : bibliothèque ≥10 mots-images par lettre (data/contenu.json mots_plus, public/img/NN_k.svg k≥4, audio null = synthèse) ; mWord() = tirage sans répétition (sac WBAG par lettre). Testé Playwright 390 px (sac, fiche 15 mots) ; arabe/voix à relire par Youssef.

v1.2 (16/12) : jeu xu Phrases d'usage (tuile xub, onglet Histoires ; PU 55 phrases, PUN pools par niveau, scènes SVG puS = personnages FM + bulle emoji ; 3 × 10 niveaux via #lv, hors carte AVG0). Testé Playwright 3 tailles + partie complète 390 px ; voix = synthèse, arabe à relire par Youssef ; emojis selon la police du système.

v0.92 (16/12, PR parcours boss) : monde suivant = tous niveaux ≥1 étoile + boss « Le coffre du gardien » vaincu (bsStart/bsMake, #bs, clé alifba.boss.<profil>.<monde>, 5 serrures, énigmes l/f/w/c/s/k variées, choix 3→4→5 selon difficulté, décor du monde) ; satellite bonus (noeud k:"s" après le coffre, BONL, ouvert si tout ≤ monde a 3 étoiles + boss). Testé Playwright 390/844x390/1000 (boss complet), carte vérifiée ; pas d'appareil réel. Reste : satellites = jeux déjà existants (aucun jeu hors niveaux), à valider ; « Niveau suivant » libre = PR 101.
v0.91 (16/12) : jeu xh Histoires (20 histoires HIST, {n} = prénom du profil, texte sans accord de genre) ; onglet Histoires, AVG0 = 25 jeux. Pages lues par voix() automatiquement (exception aux consignes : c'est le contenu). Testé Playwright 3 tailles, parties complètes 390 px ; texte à relire par Youssef.

v0.93 (16/12) : Histoires = bibliothèque (sections #hl, #hr ; HIST 20 histoires en arabe vocalisé, première personne, {n} en arabe via HNA) ; jeu xh de v0.91 retiré. Voix = synthèse arabe (play/tts), à contrôler à l'oreille. Pas de lecture auto.

v0.79 (16/12) : jeux xk Les couleurs, xj Les jours, xf La famille (XS, XR, HELP, AVG0 = 24 jeux, tuiles xkb/xjb/xfb dans Monde). Voix = synthèse (SLALL K*/J*/F*). Testé Playwright 3 tailles ; pas d'appareil réel. Dessins de la famille à valider par Youssef.

v0.75 (16/12) : bouton « Niveau suivant » en fin de partie (lvNxBtn pour jeux lvEnd, vfnx, slnx) ; Rejouer refait le même niveau. Testé Playwright 390 px (gm) ; vf/sl non joués.

v0.73 (16/12) : séries à thème : base TH (NPL/nAr/TB/thTour/xAns2) ; jeux xn « Les chiffres » (٠-١٠٠, sections XS, tuile xnb) et xq « Le chameau dit » (corps, tuile xbd), onglet Monde, AVG0 = 21 jeux × 30 mondes. Voix = synthèse (SLALL N*/C*), à contrôler. Testé Playwright 4 tailles + partie complète 390 px ; pas d'appareil réel.

v0.65 (16/12) : renderMap réécrit (PR décors, UNP/UNA/UNR univers, LUN leçons, uniSet), AVG0 = 19 jeux × 30 mondes, NG. Maquette validée : https://claude.ai/artifact/KtidSDLyAap6rn6H8qFyy9. Seuil 3 étoiles = 100 %.

v0.62 (16/12) : carte : piège CSS résolu (#home #map pour surclasser #map{overflow:hidden}), THM = 10 univers, LTH = 3 univers de leçons. Appareil réel : Youssef a signalé défilement bloqué + premiers niveaux masqués (corrigés, non revérifiés sur téléphone).

v0.57 (16/12) : carte unique scrollable (#map > #mw > #mbands/#mpath/#nodes, MSEQ = leçons ch.1-3 + 30 mondes AVW, renderMap réécrit). Les pages-chapitres/flèches sont masquées.

v0.55 (16/12) : aventure des jeux = pages CHI>=CHAP.length (AVW 30 mondes, AVG jeux par difficulté, renderAv, avN/avSt/avOpen). Progression lue via lvP(g,d). Test : Playwright seulement ; flow.js trop long (>100 s).

v0.48 (16/12) : parcours façon jeu à niveaux (CSS .nd brillants), satellites bonus BON[chap][étape] (jeu ouvert si étape réussie), guide #gd (UNI). Testé Playwright seulement. Piste : chemin plus sinueux/ramifié.

Mis à jour : 15/12/2026 · fil « Construire le parcours d'aventure Alif Ba »

Bibliothèque PDF de référence (nospetitsmusulmans.com) : voir docs/bibliotheque-pdf.md.

En ligne : voir le dernier run Pages (vérifié par l'API ; github.io injoignable depuis Claude).

| Version | Contenu | État |
|---|---|---|
| v0.7 à v0.10 | Construis le mot, Arrose la lettre, Voyelle magique, Maison des lettres | livrées |
| v0.10.1 | Écoute et touche tient en paysage téléphone | livrée (PR #14) |
| v0.11 | Parcours d'aventure, chapitre 1 « Le jardin des lettres » | livrée (PR #15) |
| v0.12 | Chapitre 2 « Le village des voyelles », conseils ح ص ض ع, ضِرْس = molaire | livrée (PR #16) |
| v0.13 | Chapitre 3 « L'atelier des mots » (soukoun), page parents « Vérifier les sons » | livrée (PR #17) |
| v0.14 | Coin « Mes trésors », « ? » sur toutes les pages, option consignes vocales | voir PR |
| v0.16 | Jeu « Loto des sons » : 3 difficultés × 10 niveaux (lettres, syllabes, jumelles + soukoun), tuile dans Jeux ; GAMES.lm prêt pour une étape du parcours | voir PR |
| v0.25 | Prononciation arabe des consignes : lexique audio partagé (data/lexique-audio.json), consignes en segments [[terme]], gestionnaire audio commun voix()/vxStop() | voir PR |
| v0.20 | Jeu « Memory des lettres » : 3 difficultés × 10 niveaux (section #ym, tuile #memo, clé alifba.memory_prog) | voir PR |
| v0.22 | Jeu « Vrai ou faux » (3 difficultés × 10 niveaux, progression par profil `alifba.vf_nv.<id>`) + section Loto refermée (cachait Chasse aux points) | livrée (PR #27) |
| v0.24 | Jeu « Lettres qui tombent » : 3 difficultés × 10 niveaux (section #fq, tuile #play6, clés alifba.tombent_prog / tombent_best) | voir PR |
| v0.27 | Touche Retour du téléphone = écran précédent (popstate → Échap, garde history si hors écran principal) ; version à côté du titre (#vno3) | voir PR |
| v0.44 | Renard expressif #mas (états attente/réflexion/succès/échec via data-s, FOXE(s), MAS.set) ; réagit aux classes yes/ok/no/shk dans les sections de jeux (MG) ; option Réglages « mas » | testé Playwright 390×844, 844×390, 1200×800 |
| v0.26 | 3 difficultés × 10 niveaux pour Écoute et touche, Ballons, Arrose, Voyelle magique (Défi), Maison : écran commun #lv (lvOpen/lvCur/lvEnd, LVG), clé alifba.niv.<profil>.<jeu> | voir PR |
| v0.32 | Train des formes : Facile intrus de forme, Moyen/Difficile position de la lettre (début/milieu/fin) ; poissons ≥ 80 px paysage ; panneau de fin .xe[hidden] corrigé | voir PR |
| v0.31 | Jeux Pêche aux lettres (xp), Train des formes (xt), Chanson de l'alphabet (xc) : 3 × 10 niveaux via #lv, sections créées en JS (bloc « v0.29 »), clé alifba.niv.<profil>.<xp/xt/xc> | voir PR |
| v0.28 | Écran de niveaux unique #lv pour tous les jeux : adaptateurs LVG[g].pg(d)→{o,s} / play(d,n) sur les clés existantes ; nouvelles clés memory_best, vf_best.<profil> | voir PR |
| v0.29 | Chameau guide (CAMS, fin de partie lvEnd, option cam) + Réglages sonores : volume vol, vitesse vit (mkA, ttsU), voix française = consignes_auto | recette 390×844 et 1200×800 | 
| v0.30 | Jeu « Trace la lettre » : section #zt, tuile #trace, 3 × 10 niveaux via #lv (LVG.zt), clés alifba.trace_prog / trace_best ; tracé = couverture du masque de la lettre (canvas) | voir PR |

## Parcours (v0.11) — code dans src/index.html, bloc « v0.11 : parcours d'aventure »
- CHAP : chapitre 2 = kasra, damma, défi Voyelle magique, د ر و, non-liantes, lecture وَلَد (6 étapes, clés "1.i"). Chapitre 3 « L'atelier des mots » = ك ز, soukoun, défi 4 signes, كَلْب مَوْز (5 étapes, clés "2.i", mots enregistrés). Chapitre 4 « La bibliothèque des histoires » = Bientôt.
- CHAP : chapitre 1 = ب م ل ج, 7 étapes (découverte, Écoute et touche, Arrose, Maison, fatha + Ballons en mode lettres, formes + Construis niv. 1, assemblage niv. 3, lecture + sens par image). Chapitre 2 « Le village des voyelles » affiché « Bientôt ».
- Mode étape : variable ST ; les jeux lisent ST.L (lettres), ST.W (mots), ST.nv, ROUNDS ; xEnd → stNext ; xClose → stQuit.
- Suivi par profil : alifba.profils, alifba.profil, alifba.p.<id> = {s étapes, it items L<id>/S<id><voy>/W<mot>/R<mot>, cf confusions, vu, son, aide, pg}.
- Règles : acquis = 3 réussites sans aide sur ≥ 2 jours ; à revoir = erreur sur acquis ou e ≥ 3 et e > o ; étape réussie si ≥ 60 % du premier coup ; étoiles 3/2/1 à 90/70 %.
- v0.14 : trOpen() / #tr (Trésors) ; CA()/sayC() = consignes lues seulement si alifba.consignes_auto ; HELP.home/jx/pth/ov/win/tr. Le fil « Défi du jour + récompenses » complète #tr (badges, série, clé r).
- Build : tools/build.py injecte désormais formes et se_lie_a_gauche.

- v0.15 Tableau de bord parent : fenêtre #tb (tbOpen) depuis Parents ; temps actif P.t[date] en secondes (60 jours max), compté par tranches de 15 s si visible et touché < 60 s.
## v0.17 — défi du jour et récompenses (bloc « v0.17 » dans src/index.html)
- Clé r du profil : {st autocollants (mots arabes), b médailles, j jours d'activité (60 max), dj jours de défi réussi}. Jour d'activité = réussite (trk) ou fin d'étape.
- Défi = étape x.t="d" (dfStep, rev:1 donc n'écrit pas P.s) ; autocollant si réussi (≥ 60 %) une fois par jour ; autocollant aussi à la 1re réussite d'une étape.
- Album : 24/28 derniers affichés (pas encore de pages au-delà).

- v0.18 Coin des parents : accès par multiplication (#pq, pqNew), onglets #ptabs (ppTab : pst/pre/pen/pap), user-select:none global + selectstart bloqué hors champs.
## v0.21 Chasse aux points (fil « Créer le jeu Chasse aux points »)
- Section #pc, tuile #kpt, HELP.pc, code « v0.14 jeu Chasse aux points » (préfixe k). Niveaux kCfg(n) n = 0..29 ; progression alifba.points_prog {n: étoiles}.
- Points colorés = calque lettre complète (corail) sous le squelette sans points (ٮ ح د ر س ص ط ع) en encre ; formes liées via tatweel, affichées en encre seule (le calque ne coïncide pas dans ces formes).
- Pas encore d'étape dans le parcours (à prévoir quand ت ث arriveront dans un chapitre).

## Tests effectués (contrôles automatiques Playwright, pas d'appareil réel ni d'enfant)
- v0.23 : Échap depuis Memory (choix et partie), Écoute et touche, Loto, Construis le mot, Vrai ou faux → Jeux puis parcours ; Échap dans une étape → carte.
- v0.24 : partie complète Lettres qui tombent à 6 tailles (clair/sombre), déblocage du niveau 2, Difficile 10 (4 fruits, sœurs), cibles ≥ 80 px, Bravo en 360 px ; tous les jeux ouverts/fermés, Jeux sans défilement.
- v0.15 : tableau de bord sans défilement à 5 tailles × clair/sombre, sans erreur console ; compteur de temps vérifié avec horloge simulée.
- v0.20 : Memory Facile 1→10 joué (déblocage niveau par niveau), erreur de paire, Difficile niveau 10 (16 cartes) à 6 tailles × clair/sombre, 7 jeux libres ouverts/fermés sans erreur JS.
- v0.13 : 18 étapes des 3 chapitres jouées de bout en bout ; page Vérifier les sons sans débordement.
- v0.12 : chapitres 1 et 2 joués de bout en bout (13 étapes) ; erreurs → consolidation puis suite ; carte et démos sans débordement (390×844, 844×390, 360×640).
- Chapitre 1 joué de bout en bout (7 étapes, enchaînements, réussite, page du livre, carte finale).
- Affichage sans défilement ni contenu coupé : 5 tailles × clair/sombre (carte, Jeux, étape, réussite, parents) ; 7 jeux libres inchangés.
- Jeux libres : fin, niveaux, retour à Jeux ; toucher-poser dans Construis le mot ; suivi par profil.

## Reste
- Demande Youssef (15/12) : ~10 niveaux × 3 difficultés pour chaque jeu ; fait pour Memory seulement. Memory pas encore utilisé dans les étapes du parcours.
- Voyelles longues, tanwin, hamza, ة : jeu v0.39 en synthèse (aucun natif) ; à remplacer par des enregistrements natifs. Chadda, article, bibliothèque : à faire.
- Animation des raccords dans Construis le mot ; lettres non liantes ا د ذ ر ز و (chapitre 2).
- Audio (v0.19) : 29 mots sur 84 enregistrés (Antura, provenance data/audio-antura.json) ; 55 en synthèse faute de fichier Antura exact (8 variantes écartées : تُفَّاحَة, ظُفْر, نَمِر, يَد, بَطَّة, وَرْدَة, شَجَرَة, قِطّ). Contrôle technique fait, validation phonétique des 20 nouveaux à faire par Youssef. Soukoun : fichiers Antura *_sukun, nature (consonne seule ou أَبْ) non vérifiée à l'oreille. Antura a aussi 15 tanwin, aucune voyelle longue ni chadda.
- Lecteur commun play() : garde snd!==a + AbortError ignoré (corrige la synthèse fantôme de l'ancien mot lors d'un changement rapide).
- Niveaux des jeux libres encore communs à tous les profils.
- Test sur Android réel et avec les enfants : à faire par Youssef.

## Blocages
- Aucun. Le site github.io n'est pas joignable depuis Claude : vérification par l'API des déploiements.

- Fusions parallèles : vérifier après chaque rebase que `<section` et `</section>` sont en nombre égal dans src/index.html (les conflits avalent la fin des sections de jeu).
- Connu (pas corrigé) : Échap sur l'écran de choix de Memory ne ramène pas à Jeux.
## v0.25 Lexique audio et consignes en segments
- Écrire un terme arabe dans une consigne : [[id]] (ids du lexique : fatha kasra damma soukoun chadda L1..L28). sayFr/sayC/fr passent tous par voix() : segments fr (synthèse) / audio (fichier), pause 120 ms, jeton VXT ; tout son (play) ou fermeture (vxStop) annule la suite. txt() pour l'écrit.
- Contrôle fait : provenance de chaque fichier (corrélation avec l'original Antura, meilleure correspondance sur 51). Écoute humaine NON faite. Manquant : tanwin (تَنْوِين). Futur : consignes fixes enregistrées par une voix bilingue.
- window.ABT exposé seulement sur localhost (recette Playwright).
- v0.28.3 : c'est ث qui sonne « k » (Youssef s'était trompé de lettre en v0.28.1) : lettre_04, syllabe_04_*, lexique L4 → synthèse, ث hors jeux de syllabes ; syllabes ت rétablies. Nom de ت toujours en synthèse (v0.26.1) : à réécouter, peut-être signalé à tort aussi. Nouvel enregistrement de ث à fournir.

| v0.41 | Jeux « Course du chameau » (xr, tuile xcm) et « Labyrinthe alphabet » (xl, tuile xlb) : 3 × 10 niveaux via #lv, sections XS/XR, clé alifba.niv.<profil>.<xr/xl> ; testés Playwright 4 tailles | voir PR |
| v0.39 | Jeu « Sons longs » (section #sl, tuile #slt, LVG.sl, clés alifba.sl_nv.<profil>/sl_best.<profil>) : voyelles longues, tanwin, hamza, ة ; 3 × 10 niveaux ; sons en SYNTHÈSE à contrôler (Parents > Vérifier les sons > À contrôler, clés sons_ko S…) | recette Playwright 5 tailles |
| v0.35 | Pêche aux lettres : poissons SVG, canne à pêche (xpCast), bulles | voir PR |

| v0.38 | Pêche : décor, poissons mobiles, hameçon | voir PR |
