# Noms vocaux des images — 1.74

L’inventaire `tools/audit_image_audio.py` couvre les 347 illustrations pédagogiques des mots, exemples de sons et lieux. Il utilise les mêmes clés Unicode vocalisées que le lecteur et ne rapproche jamais les mots par leurs seules consonnes. Les avatars, décors et icônes de navigation ne sont pas des cartes de vocabulaire.

49 fichiers Shtooka/Alis et Lingua Libre complètent les noms sans enregistrement exact. Les associations existantes valides sont conservées. Les auteurs, licences, liens des originaux et dérivés officiels sont indiqués dans `data/prononciations.json` et copiés dans les crédits hors connexion. Conversion mono MP3 avec normalisation du volume, sans changement de vitesse ni de hauteur.

À ce stade, 257 images possèdent un fichier enregistré. Les 88 noms (90 images) sans correspondance conservée sont inventoriés dans `docs/image-audio-remaining174.json` ; la proposition de génération payante a été refusée. La recherche d’enregistrements Wikimedia existants se poursuit dans `audio-wiki-1.75.md`. Ne pas annoncer une couverture totale ni le correctif de l’épicerie avant son intégration.

La ville prononce le nom de la pancarte du lieu effectivement visité, même après un choix incorrect, puis répète la question. Le jeton audio et la session empêchent un ancien callback de relancer une question après la fermeture du jeu. Les scores et trajets ne changent pas.

Validation : `test_image_audio174.py` vérifie le décodage et le niveau sonore de chaque fichier, les clics réels du gestionnaire commun sans voix arabe système, les arrivées et les réécoutes dans les deux jeux de ville, le score, les formats portrait/paysage et la présence dans le cache hors connexion. Le mode temporaire `IMAGE_AUDIO_PARTIAL=1` limite explicitement le contrôle aux images déjà couvertes ; le mode normal exige les 347.
