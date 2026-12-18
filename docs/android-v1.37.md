# Livraison v1.37 — Web et APK

La même source de jeu sert aux deux versions. Le logo intérieur n'est pas modifié ; seules les quatre icônes d'installation web et l'icône adaptative Android ont été remplacées avec le logo fourni, son texte et son étoile.

Demandes intégrées :

- aucune proposition automatique d'aide après attente ou erreurs ; la première ouverture d'un jeu ne lance plus d'aide automatiquement ;
- appui simple sur le renard : menu habituel ; double appui : contenu arabe de la question, sans consignes françaises ;
- animation partagée `flyStar`, réutilisée avec le bon élément comme origine et le compteur comme destination ; pas de halo/coche supplémentaires ;
- sécurité de l'animation : cible et destination existantes et visibles, mouvement réduit respecté, retrait des étoiles lors d'un changement d'écran ;
- sons cartoon validés, musique légère et priorité du son pédagogique conservés.

Le dossier `android/` contient la coque sécurisée, son adaptateur vocal et le projet Gradle reproductible. `downloads/android/` contient l'APK signé, l'empreinte et les informations de version. Les clés et mots de passe sont exclus de Git et sauvegardés séparément dans une archive privée du propriétaire.

Validation web : ouverture des 26 jeux à quatre tailles (104 cas), décodage des 17 fichiers d'ambiance, ordre réaction/pédagogie, baisse de la musique sous la voix sans arrêt, préférences et rechargement hors connexion. Test ciblé du double appui, appui simple, erreurs répétées et nettoyage des étoiles : aucun déclenchement d'aide, aucune erreur JavaScript.

Les progrès du navigateur et ceux de l'APK sont distincts. Aucune migration des formats de progression. Un retour à la version web 1.36 est possible par revert du commit 1.37 ; les nouvelles installations Android doivent conserver le même certificat et augmenter leur versionCode pour les mises à jour.

Compilation finale : `assembleRelease lintRelease` réussie (zéro erreur Lint). APK release vérifié par `apksigner` (signature v2, RSA 3072) et `zipalign`. Le HTML et les fichiers audio/CSS/JS embarqués ont été comparés à la construction web courante ; seules l'adaptation vocale Android et la désactivation du service worker diffèrent. VersionCode 13700, cible API 36, minimum API 26, aucune bibliothèque native. L'exécution sur téléphone physique reste à vérifier.
