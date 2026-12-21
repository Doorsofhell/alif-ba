# Recherche Wikimedia des noms illustrés — 1.75

La génération payante proposée pour les manques a été refusée. Cette mise à jour réutilise uniquement des enregistrements libres existants ; aucune génération n’a été lancée.

## Ajouts vérifiés

| Nom affiché | Sens retenu | Fichier Wikimedia | Justification lexicale |
|---|---|---|---|
| ذَهَب | or | `Ar-ذهب.ogg` | Le [Wiktionnaire anglais](https://en.wiktionary.org/wiki/%D8%B0%D9%87%D8%A8#Etymology_3) rattache explicitement le fichier au nom « gold », distinct du verbe ذَهَبَ. |
| سُلَّم | échelle | `Ar-سلم.ogg` | Le [Wiktionnaire anglais](https://en.wiktionary.org/wiki/%D8%B3%D9%84%D9%85#Etymology_2) rattache le fichier au nom « ladder », distinct de سِلْم. |
| ظَبْي | gazelle | `LL-Q13955 (ara)-Al-jahbaḏ-ظبي.wav` | L’[entrée lexicale](https://en.wiktionary.org/wiki/%D8%B8%D8%A8%D9%8A) donne le fichier et sa transcription phonétique, avec indication régionale Iraq. |

Les métadonnées des originaux Shtooka confirment la langue `arb`, le texte et le locuteur Nhaily Mustapha. Les auteurs, licences, liens Commons, originaux, dérivés et preuves lexicales des trois imports sont conservés dans `data/prononciations.json`, puis dans les crédits hors connexion. Aucun mot déjà enregistré n’a été remplacé.

## Recherche complémentaire

- 1 878 titres Commons portant le préfixe `Ar-`, hors restriction à une catégorie.
- 13 816 titres Commons portant le préfixe `LL-Q13955`, dont les mots arabes de Lingua Libre.
- 12 fichiers de la catégorie `Files uploaded by spell4wiki in ar` et 38 fichiers de `Article titles Lab-ar`.
- Entrées des 88 noms restants dans les Wiktionnaires anglais et français : 84 et 46 pages renvoyées respectivement, après normalisation et redirections.
- Recherche ciblée Commons `intitle:بقالة filetype:audio` : aucun résultat lors du contrôle. L’entrée du Wiktionnaire anglais ne fournit pas de fichier audio pour ce nom. Certains appels de recherche plein texte ont échoué avec une erreur temporaire de surcharge ; ces erreurs ne sont pas interprétées comme une absence de fichier.

Ce contrôle ne prouve pas l’absence mondiale d’un enregistrement. Il distingue les correspondances explicitement justifiées, les candidats à vérifier et les noms sans fichier trouvé dans les sources examinées.

## Correspondances non forcées

- `Ar-ظهر.ogg` : rattachement au verbe dans le Wiktionnaire anglais et au nom dans le Wiktionnaire français ; ne pas l’utiliser indistinctement pour ظَهْر et ظُهْر.
- `Ar-لعب.ogg` : rattachement au verbe لَعِبَ ; ne pas le présenter comme لُعَب.
- `Ar-ظفر.ogg` : écriture non vocalisée, sans preuve retenue pour le nom ظُفْر.
- `خَضَار` et `خُضَار` : voyelle différente ; aucun rapprochement automatique.
- Fichiers de Shahjina pour ظليم, نخلة et هدهد : candidats retrouvés, prononciation/locuteur restant à vérifier avant association pédagogique.

## Couverture et validation

`tools/audit_image_audio.py` recense désormais 261 images couvertes sur 347. Les 85 noms de 86 images encore sans fichier retenu sont listés dans `docs/image-audio-remaining175.json`, notamment l’épicerie. Leur présence dans ce rapport ne signifie pas qu’aucun fichier ne pourra être trouvé ultérieurement.

`test_image_audio174.py`, avec `IMAGE_AUDIO_PARTIAL=1`, contrôle les fichiers enregistrés, les clics des images sans voix arabe système et la lecture à l’arrivée/réécoute dans les deux villes en portrait et paysage. Le bijoutier, dont la pancarte ذَهَب dispose maintenant d’un fichier, est inclus dans ces parcours. Le mode normal du test continue d’exiger les 347 images et signale les manques ; la couverture totale n’est pas annoncée.
