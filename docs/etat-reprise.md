# État de reprise — Alif Ba

Mis à jour : 2026-12-14 23:10 UTC · fil « Construire le parcours d'aventure »

## Version examinée
- main = v0.6.3, commit f9037f7 (PR #8). Aucune PR ouverte.
- Jeux engagés NON présents sur origin (aucune branche poussée) : Construis le mot (v0.7, branche …e1veby), Arrose la lettre (v0.8, …msvxxz), Voyelle magique (v0.9, …msdtrt), Maison des lettres (v0.10, …78s6xl). Repris chacun dans leur fil.
- Le développement du parcours démarre après leur fusion sur main (rebase obligatoire : tout est dans src/index.html).

## Inventaire de main (v0.6.3)
- Code : src/index.html (603 l., écrans en overlays #pth chemin, #ov fiche lettre, #gm Écoute et touche, #bm Ballons), sw.js, build tools/build.py → dist/.
- Stockage local (préfixe alifba.) : entendues (étoiles d'écoute), vue, jeu_niveau, ballons_niveau, aide_vue. Pas de profils, pas de suivi de compétences, pas de coin parents.
- Données (data/contenu.json) : 28 lettres (nom, son_enfant, formes seule/début/milieu/fin, se_lie_a_gauche, mot + 2 mots_plus illustrés), 6 signes, syllabes a/i/ou/soukoun (28×4 MP3), 4 petits_mots (بابا ماما درس كتب), ordre_apprentissage.
- Audio : 154 MP3 ; 84 mots illustrés dont 9 avec enregistrement, 75 en synthèse. Non liantes : ا د ذ ر ز و.
- Ce que chaque jeu enseigne réellement :
  - Fiche lettre : ENTENDRE nom de lettre + mot exemple (pas le son isolé).
  - Écoute et touche : RECONNAÎTRE la forme isolée à partir du nom (2 niveaux).
  - Ballons de syllabes : discriminer des syllabes lettre+voyelle courte à l'écoute.
  - (à venir) Arrose la lettre : reconnaissance, entraînement ; Maison des lettres : reconnaissance (porte) ; Voyelle magique : manipuler fatha/kasra/damma/soukoun ; Construis le mot : assembler, formes liées, lecture.
- Manques : formes contextuelles jamais évaluées, voyelles longues non enseignées, aucun mot court sans madd/shadda pour débuter, audio mots incomplet.

## Plan chapitre 1 — « Le jardin des lettres » (ا ب ت م)
Choix : 4 lettres permettant de lire vite بَابَا، مَامَا، بَاب (image porte existante). ا long présenté en démonstration accompagnée (étape 6) avant tout exercice évalué.
1. Bonjour ا et ب — fiche lettre (démo nom + son « b »), puis Écoute et touche 2 choix.
2. Voici ت — démo, Écoute et touche ا ب ت (3 choix), réemploi Arrose la lettre.
3. Voici م — démo, Maison des lettres ا ب ت م.
4. Les formes — ب ت م seule/début/fin, ا ne s'attache pas à gauche (animation raccord) ; exercice : retrouver la même lettre sous 2 formes.
5. Le petit trait fatha — Voyelle magique limitée à fatha : بَ تَ مَ ; Ballons بَ/تَ/مَ.
6. ا allonge le son — démo بَ → بَا, مَ → مَا ; Ballons بَ/بَا.
7. Je lis ! — Construis le mot بَاب، بَابَا، مَامَا (toucher ou glisser), lecture synchronisée, puis choisir l'image (sens). Destination : page 1 du petit livre + célébration.
Révision : chaque étape réinjecte 1 à 2 items « à revoir » des étapes précédentes.

## Suivi des acquis (règles initiales, configurables, non validées scientifiquement)
- Par profil (alifba.p.<id>.*), par item (lettre:nom, lettre:forme, syllabe, mot) : découvert → entraînement → acquis → à revoir.
- Acquis = 3 réussites sans aide dont 1 lors d'une séance ultérieure. Réussite après aide comptée à part. Erreur sur un acquis → à revoir. Confusions mémorisées (paire lettre attendue/choisie).
- Étoiles = récompense ludique (0 à 3 selon réussites sans aide), distinctes de la maîtrise. Anciennes « entendues » conservées, jamais converties en acquis.
- Continuer = 1re étape non terminée, sauf item « à revoir » ancien de > 1 séance → consolidation courte d'abord.

## Écrans à réaliser (maquette 14/12)
Mon aventure (carte 7 nœuds, drapeau « À toi ! », Continuer) · Une petite étape (étape n/7, progression, gros bouton son, 2-3 choix 80 px, aide) · Je progresse (prénom, message, étoiles, aperçu suite, Continuer / Rejouer / Parcours). Barre Parcours / Jeux (écran unique avec tous les jeux) / Parents (protégé). Profil enfant en haut à droite (Amir, Iyed).

## Reste
A fait (inventaire), B fait (plan ci-dessus). C → G après fusion de v0.7 à v0.10.
## Tests effectués
Aucun (lecture seule).
## Blocages
Attente de la fusion des 4 jeux. Mécanisme parental « déjà retenu » introuvable dans main : proposé = maintenir appuyé 3 s + calcul simple.
