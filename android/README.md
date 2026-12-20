# Alif Ba — Android

Application Android autonome et signée, embarquant le même jeu que la version web. Fonctionne dès la première ouverture sans télécharger le site. Les sons, images, polices et musiques sont inclus.

- Identifiant : `io.github.doorsofhell.alifba`
- Version des sources : `1.60`, code `16000`
- Android 8.0 minimum (API 26), cible Android 16 (API 36)
- Aucun code natif lié à une architecture : APK universel, compatible ARM64 et x86_64, sans bibliothèque native soumise à l'alignement 16 Ko
- Profil de diffusion : release, non débogable, signature de production
- Ressources locales servies sur l'origine HTTPS réservée Android par `WebViewAssetLoader`, sans autoriser l'accès aux fichiers ou au contenu du téléphone
- JavaScript requis pour le jeu ; son interface Android n'est accessible qu'aux fichiers embarqués. Les liens externes s'ouvrent dans le navigateur, jamais dans la vue qui possède cette interface.
- Aucun droit caméra, stockage, localisation ou microphone. Le service de reconnaissance Android, ouvert uniquement sur demande « Parle-moi », gère sa propre interface et ses autorisations.
- Lecture arabe/française de secours via la synthèse Android. Les enregistrements restent prioritaires ; les mots sans fichier nécessitent une voix arabe installée. Une voix réseau du moteur Android peut nécessiter Internet.
- Arrêt des sons en quittant l'application ; bouton Retour Android pris en charge par AndroidX.
- Le logo intérieur du jeu reste inchangé. Les icônes de lancement seules ont été adaptées avec le texte « Alif Ba ».

## Construire

Prérequis : JDK 17 ou 21, SDK Android 36 et Build Tools 36.0.0, Python 3.

```sh
export ANDROID_HOME=/chemin/vers/android-sdk
export ALIFBA_KEYSTORE=/chemin/prive/alifba-release.p12
export ALIFBA_STORE_PASSWORD='mot de passe de la sauvegarde privée'
export ALIFBA_KEY_PASSWORD="$ALIFBA_STORE_PASSWORD"
cd android
./gradlew assembleRelease lintRelease
```

La tâche `prepareWeb` reconstruit `dist/` puis l'embarque sans modifier les sources du site. Le seul adaptateur réservé à Android fournit la synthèse et la reconnaissance vocales ; le service worker du navigateur est désactivé dans l'APK car tous ses fichiers sont déjà disponibles hors connexion.

Ne jamais stocker de clé privée, de mot de passe ou de fichier `local.properties` dans GitHub. La clé de cette première version est sauvegardée séparément dans les fichiers privés du propriétaire. La même clé doit signer les mises à jour, avec un code de version strictement supérieur à 13700.

Le wrapper Gradle et les dépendances sont fixés pour permettre de reconstruire cette version. Après compilation, vérifier avec `apksigner verify --verbose --print-certs` et `zipalign -c -P 16 4`.

## Installation et mises à jour

L'APK public et son empreinte SHA-256 sont dans `downloads/android/`. Autoriser l'installation de ce fichier depuis le navigateur lors de la demande d'Android. Il s'agit d'une distribution directe, pas d'une publication Google Play. Une mise à jour signée avec la même clé conserve les données de l'application.

Les progrès web et Android restent dans des stockages distincts : une nouvelle installation de l'APK ne récupère pas automatiquement les données du navigateur. Les données existantes du site ne sont pas modifiées. Désinstaller l'APK efface ses données.

## Dernière génération

L’APK 1.60 embarque la version web 1.60 : les phrases d’usage revues et illustrées, sept audios supplémentaires et l’accès direct aux dix thèmes des histoires dans Jeux. Même certificat de production que les versions précédentes ; mise à jour sans désinstallation. Recette et empreinte : `docs/android-v1.60.md`. Les téléchargements historiques publics restent conservés ; cette génération est livrée sous la forme d’un fichier APK unique.
