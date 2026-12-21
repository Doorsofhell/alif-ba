# Diversité des voix pour les images — 1.76

La demande autorise désormais des voix différentes, à condition de rester adaptées à l’apprentissage. La continuité du timbre et l’identité du locuteur ne sont donc plus des critères d’exclusion. Les enregistrements déjà fonctionnels ne sont pas remplacés.

## Sélection

| Nom | Auteur / collection | Licence |
|---|---|---|
| نَخْلَة — palmier | Shahjina / Lingua Libre | CC0 |
| هُدْهُد — huppe | Shahjina / Lingua Libre | CC0 |
| ذُرَة — maïs | Rashed Aljahdali / Lingua Libre | CC BY 4.0 |
| ظُفْر — ongle | Nhaily Mustapha, Vion Nicolas / Shtooka-Alis | CC BY 3.0 US |

Les fiches Commons, auteurs, textes d’origine, licences, liens des originaux et dérivés sont associés explicitement aux quatre fichiers dans `data/prononciations.json` et copiés dans les crédits hors connexion.

## Contrôles et limites

- Fichiers courts contenant le mot isolé ; absence d’écrêtage détecté dans les originaux.
- Réduction des silences de bord avec marge et harmonisation vers -17 LUFS, plafond -1,5 dB. Vitesse et hauteur conservées.
- Recoupement local gratuit avec Faster Whisper small, sans amorce lexicale. Les sorties phonétiques indicatives `NAKHLA`, `HOOD HOOD`, `ZURA` et `ZOOFAR` appuient les associations retenues ; elles ne constituent pas une transcription phonétique certifiée.
- La reconnaissance de mots isolés a montré des erreurs : elle est utilisée comme indice complémentaire, jamais comme justification automatique d’un rapprochement par consonnes.
- Renard et autruche restent à confirmer : les informations et résultats disponibles ne permettent pas de conclure suffisamment sur leur prononciation. Le fichier `Ar-ظهر.ogg` n’est toujours pas associé au dos ou à midi.

Aucune écoute humaine exhaustive ni certification phonétique n’est annoncée. Aucune génération vocale payante n’a été lancée. La sélection conserve des mots isolés, des niveaux sonores homogènes et des correspondances explicitement documentées.

## Validation dans l’application

`test_image_audio174.py` avec `IMAGE_AUDIO_PARTIAL=1` vérifie les 265 images couvertes : décodage et présence de signal, lecture effective après clic sans voix arabe système, puis arrivée/réécoute des lieux, notation et parcours guidé en portrait et paysage. Les 81 noms de 82 images encore sans fichier retenu sont recensés dans `image-audio-remaining176.json`, dont l’épicerie. La couverture totale n’est pas annoncée.
