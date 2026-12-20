# APK 1.60 — dernières évolutions des jeux

- Application : `io.github.doorsofhell.alifba`, version `1.60`, code `16000`.
- Base web : commit `4bcb1d70d1dbb96fc63da12e1edfa5170cf0db0b`, version 1.60. Inclut les phrases d’usage 1.59 et l’onglet Histoires et comptines 1.60.
- Construction `assembleRelease lintRelease` réussie avec les dépendances existantes.
- APK release non débogable ; signature v2 avec le certificat des versions précédentes.
- Certificat SHA-256 : `2d77e158dca7cdc87ff2c7987fa787d6a8125057fe85e1ec200c338b52ff2d6c`.
- `apksigner verify`, `zipalign -c -P 16 4` et intégrité ZIP réussis.
- 803 ressources web comparées octet par octet au site construit, dont 244 fichiers du répertoire speech et les quatre atlas des 55 nouvelles scènes. index.html ne diffère que par l’adaptateur Android et la désactivation du service worker. Anciens téléchargements APK et `.nojekyll` exclus normalement.
- Android 8.0 minimum (API 26), cible API 36 ; APK universel sans bibliothèque native.
- Identifiant, origine locale et signature conservés : mise à jour sans désinstallation ni effacement volontaire des profils/progressions. Installation physique non effectuée dans cette recette.
- Aucun fichier de signature privé dans l’APK ; clé conservée hors dépôt.

Fichier livré : `Alif-Ba-1.60.apk`, 47294564 octets.

SHA-256 : `5e9031c070b3f1048ba1105cf3f3547044068519b416d092c91c5d4d5d51838f`.
