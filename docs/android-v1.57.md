# APK 1.57 — version web 1.57

- Application : `io.github.doorsofhell.alifba`, version `1.57`, code `15700`.
- Base web : commit `e146e1516a2cde7de5096f30fc743949a18f3e33` ; aucun changement d’illustration ni de contenu pour l’empaquetage.
- Compilation `assembleRelease lintRelease` réussie hors connexion avec les dépendances existantes.
- APK release non débogable ; signature v2 avec le même certificat de production que les APK 1.37 et 1.43.
- Certificat SHA-256 : `2d77e158dca7cdc87ff2c7987fa787d6a8125057fe85e1ec200c338b52ff2d6c`.
- `apksigner verify`, `zipalign -c -P 16 4` et intégrité ZIP réussis.
- 773 ressources web embarquées comparées octet par octet au site construit, dont les 229 nouveaux audios. Pour index.html, seules l’injection de l’adaptateur Android et la désactivation du service worker diffèrent. Le marqueur de déploiement `.nojekyll` et les anciens téléchargements APK sont exclus normalement.
- Android 8.0 minimum (API 26), cible API 36 ; APK universel sans bibliothèque native.
- Origine locale, identifiant d’application et signature conservés pour permettre la mise à jour sans désinstallation et sans effacement volontaire des profils/progressions. Installation sur téléphone physique non effectuée dans cette recette.
- Clé de signature privée conservée hors dépôt ; aucun secret dans l’APK.

Fichier livré : `Alif-Ba-1.57.apk`, 43986378 octets.

SHA-256 : `c067697a6bcce49c6cef87efd5e7790a6864933ac117b03bc819d2ece50d6f4b`.
