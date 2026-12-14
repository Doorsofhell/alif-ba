# Alif Ba — أَلِف بَاء

Application web très simple pour apprendre les lettres de l'arabe classique (fusha), pour les francophones, utilisable par un enfant de 6 ans : gros boutons, couleurs, sons, aucune lecture obligatoire.

## Version actuelle : v0.1
- Écran des 28 lettres, des sons faciles aux sons nouveaux.
- Toucher une lettre = entendre son nom en arabe, puis un mot qui commence par elle.
- Étoile sur les lettres déjà écoutées (gardée dans le navigateur).
- Section « Nouveautés » avec le numéro de version.

Le son vient de la synthèse vocale du navigateur (voix arabe). Si l'appareil n'a pas de voix arabe, l'application le signale aux parents.

## Organisation
- `data/contenu.json` : contenu pédagogique (lettres, mots, signes, syllabes, ordre d'apprentissage).
- `src/index.html` : l'application (HTML, CSS et JavaScript dans un seul fichier).
- `tools/build.py` : injecte le contenu dans la page et produit `dist/index.html`.
- `docs/non-regression.md` : tests à rejouer avant chaque livraison.
- `CHANGELOG.md` : notes de version (les mêmes que la section « Nouveautés »).

## Construire
```
python3 tools/build.py
```
Puis ouvrir `dist/index.html` dans un navigateur.

## Versionnage
Chaque version livrée : numéro incrémenté dans `VERSIONS` (en tête du script de `src/index.html`), entrée dans `CHANGELOG.md`, liste de non-régression rejouée.
