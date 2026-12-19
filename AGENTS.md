# Alif Ba — règles de modification

- Réutiliser les composants et comportements existants avant d’en créer un.
  Toute évolution commune doit bénéficier à tous les jeux au principe similaire.
- Respecter les couleurs, formes, typographies, tailles tactiles et animations
  de l’application. Les illustrations suivent `docs/style/CHARTE_ILLUSTRATIONS.md`.
- Pour un mot prononcé après un choix, afficher ensemble ce mot arabe et sa
  vignette dans le composant commun existant `.gtl.ex`, via `showWordExample`.
  Conserver la correspondance entre le mot, l’image et le son. Ne pas révéler
  une réponse avant le choix dans les jeux où l’enfant doit la trouver.
- Préserver les profils, progressions, réglages, sons pédagogiques et le mode
  hors connexion. Vérifier les écrans portrait et paysage concernés.
- Versionner les modifications, mettre à jour le journal et exécuter les
  contrôles adaptés avant publication.
