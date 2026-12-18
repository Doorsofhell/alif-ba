# Ambiance et réactions — v1.36

## Comportement

Les sept réactions choisies dans « Renard Cartoon 7 » sont des fichiers locaux, sans abonnement ni appel à un service externe. Le Yahoo validé reste le premier succès ; le rire et l'encouragement apportent de petites variantes. Erreur, victoire et attente ont leurs propres fichiers. Le renard reçoit l'événement au démarrage réel du son, avec sa durée, et adapte son expression. Sa voix garde la vitesse et la hauteur des fichiers validés.

La musique est une composition originale, déclinée en dix arrangements pour les dix univers (les trente mondes réutilisent leurs univers). Motif commun, 112 BPM, boucles de seize mesures. Aucun extrait de Candy Crush. Les fichiers sont distribués en CC0, les voix en CC BY 4.0 avec leurs attributions dans `public/audio/fox/credits.json` et les crédits de l'application.

Le mixeur `public/game-audio.js` reste indépendant du lecteur pédagogique :

- une seule réaction du renard à la fois ; aucune file de réactions en retard ;
- la réponse attend la fin de la réaction, au plus 1,25 seconde ;
- un fichier pédagogique ou la synthèse vocale garde la priorité ;
- la musique continue sous la voix à 25 % de son niveau de fond, puis remonte doucement ;
- les transitions de questions gardent leur durée minimale, mais attendent la fin de la réponse pédagogique, avec une limite de secours de six secondes supplémentaires ;
- l'exemple de mot du bandeau ne coupe plus la lettre de réponse ;
- navigation, arrière-plan et changement d'univers annulent les réactions devenues inutiles ;
- le défaut d'un fichier d'ambiance laisse fonctionner la pédagogie.

Les bonnes réponses partagent un contour émeraude, un halo doré et une petite coche. L'animation est sur un élément séparé pour conserver les déplacements des poissons, ballons et autres objets. `prefers-reduced-motion` coupe les nouvelles animations. La relance d'aide après inactivité a été supprimée ; l'aide volontaire et l'offre après plusieurs erreurs restent disponibles.

## Réglages et compatibilité

Coin des parents → Réglages → Ambiance du jeu : activation générale, voix et musique séparées, deux volumes. Préférences dans la seule nouvelle clé `alifba.audio.v1`. Les formats des profils, acquis, étoiles, niveaux, contenus et enregistrements pédagogiques sont conservés. Le volume général existant s'applique aussi au mixeur ; sa vitesse vocale continue de concerner uniquement les fichiers pédagogiques.

Le navigateur débloque l'audio après une interaction. Les dix musiques, les sept réactions et les deux nouveaux fichiers JS/CSS sont précachés par le service worker v1.36. Les erreurs Web Audio restent silencieuses pour ne pas bloquer le jeu.

## Retour arrière

1. Immédiat sur un appareil : **Revenir aux sons précédents** dans les réglages. Pour une ouverture de secours : `https://doorsofhell.github.io/alif-ba/?audio=legacy`.
2. Retour complet du code sur demande : faire un `git revert` du commit « v1.36 », puis publier ce nouveau commit sur `main`. Préférer un revert à un reset si d'autres évolutions ont été publiées ensuite.
3. Point de référence avant intervention : branche `backup/v1.35-before-cartoon-audio`, commit `a4ba1a90476f000715c76d4fce633a4473242b38`.

Aucune de ces opérations ne nécessite d'effacer le stockage local des enfants.

## Vérification reproductible

```sh
python3 tools/build.py
CHROMIUM_PATH=/path/to/chromium python3 tools/test_audio.py
CHROMIUM_PATH=/path/to/chromium python3 tools/test_audio_edges.py
CHROMIUM_PATH=/path/to/chromium python3 tools/test_audio_rapid.py
```

Le script nécessite Python Playwright et Chromium pour les tests seulement. La composition peut être régénérée avec `tools/compose_music.py` (NumPy, SciPy, ffmpeg), sans modifier les voix. La validation automatique couvre l'ouverture des 26 jeux à quatre tailles, le décodage des 17 fichiers, le mixage, l'ordre des sons, le halo, les préférences et le cache hors connexion. Elle ne remplace pas une écoute sur les haut-parleurs du téléphone et ne constitue pas un parcours exhaustif des trente mondes sur Android/iOS physiques.

Validation du 18/12/2026 : construction, vérification syntaxique JS, 104 ouvertures, mixage et cache hors connexion réussis sous Chromium 158 sans erreur JavaScript. Le second script valide une partie complète (trois étoiles sauvegardées), la sortie pendant une réaction, Voyelle magique et le rappel d'attente sans aide. Le troisième valide qu'un ancien délai n'interrompt pas la réaction du réessai. Un ancien accès au compteur après fermeture a été protégé dans les quatre jeux concernés.
