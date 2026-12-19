# Alif Ba — أَلِف بَاء

Application web très simple pour apprendre les lettres de l'arabe classique (fusha), pour les francophones, utilisable par un enfant de 6 ans : gros boutons, couleurs, sons, aucune lecture obligatoire.

## Adresse
https://doorsofhell.github.io/alif-ba/ (publiée automatiquement à chaque fusion sur `main`, voir `.github/workflows/pages.yml`).
Pour l'installer : bouton « Installer » (Chrome, Edge) ou Partager > Sur l'écran d'accueil (Safari iPhone).

## Version actuelle : v1.46 (web)
- Premier démarrage guidé : profils multiples, prénom ou pseudo, âge, avatar ou photo recadrée.
- Changement d’enfant protégé par le calcul parental ; reprise du dernier profil.
- Installable (manifeste + service worker), marche hors connexion.
- Voix arabe enregistrée pour les lettres et certains mots, images des mots, page Crédits.
- Écran des 28 lettres, des sons faciles aux sons nouveaux.
- Toucher une lettre = entendre son nom en arabe, puis un mot qui commence par elle.
- Étoile sur les lettres déjà écoutées (gardée dans le navigateur).
- Section « Nouveautés » avec le numéro de version.

Sons : enregistrements du jeu Antura (CC BY 4.0) ; ce qui manque passe par la synthèse vocale du navigateur. Crédits complets : `public/CREDITS.md`.

## Organisation
- `data/contenu.json` : contenu pédagogique (lettres, mots, signes, syllabes, ordre d'apprentissage).
- `src/index.html` : l'application (HTML, CSS et JavaScript dans un seul fichier).
- `src/manifest.webmanifest`, `src/sw.js`, `src/icons/` : installation et hors connexion.
- `public/` : sons, images, polices et crédits, copiés tels quels.
- `tools/build.py` : injecte le contenu dans la page et produit le dossier `dist/` (même dossier pour GitHub Pages et l'artifact Claude).
- `docs/non-regression.md` : tests à rejouer avant chaque livraison.
- `CHANGELOG.md` : notes de version (les mêmes que la section « Nouveautés »).

## Direction artistique des illustrations

Toute création ou modification d’illustration doit suivre la [charte graphique validée](docs/style/CHARTE_ILLUSTRATIONS.md) et sa référence visuelle, que le travail soit réalisé depuis ChatGPT ou Claude. Le prompt commun et les critères de contrôle sont dans ce document. Son rattachement au master prompt existant attend que son emplacement soit fourni.

## Construire
```
python3 tools/build.py
```
Puis servir le dossier : `python3 -m http.server -d dist` et ouvrir http://localhost:8000.

## Versionnage
Chaque version livrée : numéro incrémenté dans `VERSIONS` (en tête du script de `src/index.html`), entrée dans `CHANGELOG.md`, liste de non-régression rejouée.

## Histoires et calendrier

Dix thèmes, 100 textes courts originaux en arabe classique, 300 niveaux. Rébus, lecture accompagnée et étoiles communes ; calendrier des jours et des douze mois grégoriens. Sources éditoriales et règles : [docs/refonte-1.44.md](docs/refonte-1.44.md).

APK validé 1.43 : https://doorsofhell.github.io/alif-ba/downloads/android/Alif-Ba-1.43.apk . La version web 1.46 est postérieure à cet APK. Le projet Android prépare la version suivante 1.46, sans modifier le téléchargement 1.43.

## Présentation et fluidité 1.45

Personnage complet partagé, cartes de famille, onglet Histoires dans Jeux, résultats harmonisés et suppression du rendu du parcours derrière les activités. Mesures et contrôles : [docs/recette-1.45.md](docs/recette-1.45.md).
