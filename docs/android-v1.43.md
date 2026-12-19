# APK 1.43 — version web validée

- Application `io.github.doorsofhell.alifba`, version 1.43, code 14300.
- Source web : commit `58761f071c1918b66e1e77a6060937bc948d6fd7`.
- Histoires et calendrier nouveaux exclus : cette livraison correspond à la
  version déjà validée, avant leur refonte.
- Compilation `assembleRelease lintRelease` réussie hors connexion.
- Signature v2, même certificat de production que l’APK 1.37 ; application
  non débogable et mise à jour possible sans désinstallation.
- Vérification `apksigner verify` et `zipalign -c -P 16 4` réussie.
- Tous les fichiers publics embarqués comparés octet par octet au site construit.
  Seuls l’adaptateur vocal Android et la désactivation du service worker diffèrent
  dans la page HTML, comme dans la version précédente.
- Pas de bibliothèque native ; minimum API 26, cible API 36.
- Exécution sur téléphone physique à contrôler par le propriétaire.

Téléchargement public : `https://doorsofhell.github.io/alif-ba/downloads/android/Alif-Ba-1.43.apk`.
Les parties binaires et leurs empreintes sont versionnées dans
`downloads/android/packages/1.43/`. `tools/assemble_android_downloads.py`
reconstitue l’APK signé sans le modifier lors de la publication Pages et vérifie
son empreinte complète. Ce découpage respecte la limite de taille du transport
de publication utilisé. Il ne concerne pas le fichier téléchargé par l’utilisateur.
Empreinte et certificat : `downloads/android/release.json`.
