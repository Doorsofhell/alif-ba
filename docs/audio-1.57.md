# Prononciations enregistrées — v1.57 (web)

Le lecteur commun recherche désormais une correspondance enregistrée exacte avant la synthèse, y compris pour `say`, les séquences, les termes des consignes et les animations de lecture. Les jeux qui appelaient directement la synthèse bénéficient du même catalogue que les cartes de mots.

## Sources et cohérence

- Antura, commit `4bea1028f6b22b6b3e901414e089602359517168`, CC BY 4.0 : priorité à la source déjà présente dans l’application. Fichiers existants réutilisés ; extension aux couleurs, jours, famille, nombres disponibles, mots et quelques sons de hamza/tanwin.
- Shtooka / Alis, CC BY 3.0 US : complément avec **Nhaily Mustapha** et **Zannane Mohamed**, identifiés par les fiches Commons et les métadonnées des originaux. Ces deux collections annoncent explicitement une destination pédagogique.
- 1 859 fichiers de la catégorie principale `Arabic pronunciation` inventoriés : 852 de Nhaily Mustapha et 591 de Zannane Mohamed identifiés. Les 13 806 fichiers de la sous-catégorie Lingua Libre en arabe ont également été inventoriés. Ce recensement ne constitue pas une écoute exhaustive.
- Lingua Libre : 60 compléments retenus de Fjmustak, Spotless Mind1988, Zakaria Mimouni et Nehaoua, dont les déclarations de langue maternelle arabe sont documentées dans les profils publics référencés. Les sources pédagogiques existantes restent prioritaires.
- 229 nouveaux fichiers locaux (93 Antura, 76 Shtooka et 60 Lingua Libre), 258 fichiers uniques référencés par le catalogue complémentaire (29 déjà présents), 265 correspondances explicites. Le mode hors connexion inclut tous les fichiers et leurs crédits.
- Conversion mono MP3 44,1 kHz 64 kb/s, silences de bord réduits avec marge, normalisation -17 LUFS / plafond -1,5 dB. Vitesse et hauteur originales conservées. Pour les originaux Ogg ralentis par Wikimedia (HTTP 429), utilisation des dérivés MP3 officiels, avec lien conservé vers l’original.

Le manifeste `data/prononciations.json` associe chaque texte à son fichier, son original et sa licence. Sa copie `audio/speech/credits.json` est accessible depuis les crédits de l’application. `tools/import_recorded_audio.py` reproduit les imports manquants sans écraser les fichiers existants.

## Couverture et limites

| Contenu | Enregistrements disponibles |
|---|---|
| Couleurs | 10/10 |
| Jours | 7/7 |
| Famille | 10/10 |
| Corps | 9/10 ; dent encore en secours |
| Mots illustrés | 173/280, contre 29/280 auparavant |
| Nombres | 1 à 11 et 13 à 19 ; autres nombres encore incomplets |
| Sons | Courts existants préservés ; 3 hamzas isolées et 7 tanwins supplémentaires |
| Mois | 7/12 ; autres mois en secours |
| Phrases, histoires | Couverture incomplète ; secours encore nécessaire |

La synthèse arabe est **conservée** pour les contenus sans fichier ou les échecs de lecture. Les textes et les exercices d’écoute restent utilisables. Il n’y a pas de nouveau réglage pour la couper ; la synthèse française des consignes reste indépendante.

Aucune voix française ou voix par défaut n’est utilisée à la place d’une voix arabe absente. La reconnaissance des fichiers conserve les voyelles et la chadda ; aucun rapprochement runtime par seules consonnes. Les homographes ambigus, les différences de vocalisation et les enregistrements déjà signalés de ت / ث ne sont pas réintroduits. Une lettre isolée de dictionnaire n’est pas assimilée à une syllabe, « بن » n’est pas utilisé pour « بَنْ », ni « بابا » pour « بَابًا ». Les flexions des histoires n’emploient que des transcriptions identiques. Les correspondances de source jugées incompatibles sont écartées.

Les contrôles de provenance, de correspondance écrite, de décodage et de niveau sonore ne remplacent pas une validation phonétique humaine à l’écoute. Les noms de lettres ت et ث restent notamment sans fichier validé. Aucun clonage vocal ni création de voix n’est effectué.

## Recette

```sh
python3 tools/build.py
CHROMIUM_PATH=/tmp/chromium python3 tools/test_recorded_audio157.py
CHROMIUM_PATH=/tmp/chromium python3 tools/test_audio.py
CHROMIUM_PATH=/tmp/chromium python3 tools/test_word_reading.py
```

Lecture réelle, préservation des voyelles, absence de synthèse lorsque le fichier existe, fichier corrompu, refus temporaire de lecture automatique sans abandon du fichier, absence de voix arabe, maintien du secours, séquences interrompues, callbacks de lecture, paramètres persistants, décodage des 229 fichiers, cache hors connexion et affichage parent portrait/paysage. Le mot construit reste visible au moins 1,6 seconde après son animation dans Mot mystère, même sans voix de secours disponible. Les cartes erronées du mode neuf questions déclenchent de nouveau la réaction audio commune avant la prononciation. Le test d’ambiance attend la question suivante après une erreur, conformément à cette règle existante. Aucune modification des règles, profils ou scores ; pas de génération d’APK.
