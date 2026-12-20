# APK 1.58 — train et exemples vocalisés

- Application : `io.github.doorsofhell.alifba`, version `1.58`, code `15800`.
- Base : sources web 1.58 de cette livraison, issues du commit principal `bc5297c35071c325cfff045e74e5e46028645357` avec les correctifs décrits dans `recette-1.58.md`.
- Compilation `assembleRelease lintRelease` réussie avec les dépendances existantes.
- APK release non débogable ; signature v2 avec le certificat de production des versions précédentes.
- Certificat SHA-256 : `2d77e158dca7cdc87ff2c7987fa787d6a8125057fe85e1ec200c338b52ff2d6c`.
- `apksigner verify`, `zipalign -c -P 16 4` et intégrité ZIP réussis.
- 792 ressources web embarquées comparées octet par octet au site construit, dont 237 enregistrements du répertoire speech. Dans index.html, seules l’injection de l’adaptateur Android et la désactivation du service worker diffèrent. `.nojekyll` et les anciens téléchargements APK sont exclus normalement.
- Android 8.0 minimum (API 26), cible API 36 ; APK universel sans bibliothèque native.
- Origine locale, identifiant et signature conservés : mise à jour sans désinstallation ni effacement volontaire des profils/progressions. Installation physique non effectuée dans cette recette.
- Aucun fichier de signature privé dans l’APK ; clé conservée hors dépôt.

Fichier livré : `Alif-Ba-1.58.apk`, 44752023 octets.

SHA-256 : `9034591cfbe758b39bfdeb24e7db30ecf550a791e94dad50c3d6d5a1334c39c6`.
