# Recette 1.58 — train et sons vocalisés

## Correspondance pédagogique

Le sélecteur commun compare la lettre arabe et son signe vocalique dans les mots vocalisés. Il privilégie un début de mot, puis une occurrence intérieure ; les fichiers enregistrés compatibles sont prioritaires dans ce groupe. Une consonne finale sans voyelle constitue un exemple de soukoun en lecture à la pause. La sélection conserve ensemble le mot, son illustration et son audio, sans remplacer un signe vocalique par un autre.

La banque initiale de 280 mots reste conservée. Dix exemples réservés aux combinaisons manquantes sont ajoutés dans `data/exemples-sons.json` et illustrés dans un atlas séparé. Huit fichiers enregistrés complètent les exemples, dont la correction de خِيَار. ضُرُوس, طُبُول et بَغْل gardent le secours par synthèse arabe. Les origines, locuteurs, licences et transformations sont conservés dans `data/prononciations.json` et les crédits embarqués.

Jeux concernés : Voyelle magique en libre et défi ; Vrai ou faux pour les syllabes courtes ; les panneaux d’écoute partagés lorsqu’ils demandent une lettre avec une voyelle, notamment Ballons de syllabes, Loto des sons et Course du chameau. Les exercices sur les lettres seules et les voyelles longues gardent leurs sélections propres.

## Vérifications

- Construction complète, présence des images et audios, 795 ressources précachées.
- `test_sound158.py` : 104 combinaisons proposées par Voyelle magique, 25 sélections chacune ; contrôle indépendant des caractères et signes, existence des médias, décodage navigateur des huit MP3.
- Même image avant/après réussite, pas de révélation anticipée, changement de lettre/voyelle en libre, passage libre/défi et titre conservé.
- Train : trois difficultés en portrait 390 × 844 et paysage 844 × 390 ; identifiants de découpe uniques. Test de pixels avec une planche témoin pour vérifier qu’aucune cellule du dessous ne traverse les marges d’un SVG rectangulaire.
- `test_ui154.py` : menus, clavier, mouvements réduits et panneaux communs Chasse aux points / Vrai ou faux / Voyelle magique, dans les deux orientations.
- `test_quiz153.py`, sélection `vm,xt` : neuf réponses, quatre bonnes/cinq erreurs, étoiles et temps de résultat inchangés.
- `test_audio_mystery156.py`, sélection `bm,lm,xr` : révélation après réussite, mauvaise réponse non révélatrice, réécoute et trois tailles d’écran.
- Contrôle visuel des captures du train et des nouveaux exemples, puis du mode libre en paysage. Ces contrôles ne constituent pas une écoute humaine exhaustive de tout le corpus.
