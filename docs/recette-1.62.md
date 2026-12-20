# Recette web 1.62

## Périmètre

Ville des lettres : 41 pancartes associées à 36 illustrations originales dans trois atlas ; 28 initiales couvertes. Une seule destination guidée en étapes 4/8 aux difficultés 1/2, sinon 3/4 choix. Plusieurs choix corrects acceptés lorsque leurs pancartes commencent par la lettre demandée. Images sans ambiguïté réutilisées par la banque commune ; noms de commerces composés exclus des exemples simples.

Réécoute : images de mots connues, exemples SVG et panneaux mystères, sans ajouter de bouton. Cartes-réponses et images déjà contenues dans un bouton conservent leurs gestionnaires. Le panneau flouté ne dévoile pas le nom de son image. Clavier Entrée/Espace, libellé de réécoute, absence d’activation depuis un écran caché.

Les voix enregistrées du projet restent prioritaires ; aucun nouvel enregistrement importé. Les nouvelles phrases utilisent la synthèse existante lorsque le texte exact ne possède pas d’enregistrement.

## Contrôles

- `python tools/build.py` : validation des images et précache des nouveaux scripts/atlas.
- `CHROMIUM_PATH=/tmp/chromium python tools/test_places162.py` : missions sur les 28 lettres, dessins distincts, chemins, partie complète, étapes guidées, choix réellement cliqués, réécoute du lieu sélectionné, clavier, changement d’image, confidentialité et trois tailles d’écran.
- `QUIZ_ONLY=mm ... test_quiz153.py` : neuf réponses, erreurs sautées, étoiles pleines/vides et temps final.
- `MYSTERY_ONLY=gm,mm ... test_audio_mystery156.py` : image cachée avant réponse, révélation cohérente, mauvaise réponse, réécoute et repli des écrans.
- `test_micro_ux161.py` : toucher, annulation, voix réelle, mouvements réduits et transitions conservés.
- `test_recorded_audio157.py` : intégrité des enregistrements et reprise hors connexion.

Disposition : 360×640, 390×844, 844×390 ; défilement vertical du quartier et aucune réduction des pancartes pour tout faire tenir sur un écran.
