# Recette ORPHEUS V2 alpha — 1er janvier 2027

- Version officielle : Godot 4.8.stable.official.6b1d9928d, SHA-512 archive vérifié.
- Contrat statique du monde : 5 tests, 0 échec. Graphe, récompenses et conditions, secrets, dimensions et marges des deux grandes salles.
- Contrat d’assets : 5 tests, 0 échec. Quatre décors, 13 poses principales, huit poses d'animation distinctes, quatre matières vectorielles, dix WAV.
- Import éditorial headless : réussi. Lancement de scène : réussi.
- Scénarios Godot : 103 assertions, 0 échec. Entrées de mouvement et saut, vrai gap A04, double saut jusqu'à plateforme, 5 boss touchés par projectiles de test, récompenses, clés/terminaux, sauvegarde/reprise, 20 salles instanciées, eau/froid, carte et extension cinquième biome contrôlés. Les scénarios atteignent les salles par interactions automatiques ou chargement direct lorsque nécessaire ; ce n’est pas un playthrough humain chronométré.
- Rendu graphique : mode Compatibility lancé localement sur le HP, captures du propre viewport en 1280 × 720, avec décors, textures et sprites réellement chargés. Images : [previews](previews/). Les captures sont des vues de recette dans un état de progression préparé, pas une partie humaine ininterrompue.
- Le contexte graphique observé était Mesa llvmpipe (rendu logiciel) et V-Sync non réglable par le driver. Ne pas annoncer 60 FPS matériels ni une performance de production. Aucun export Windows testé.
- Audio : fichiers décodables et importés, boucle/effets intégrés avec mute ; écoute/mixage et réglages avec un joueur restent à vérifier.
- Caches Godot et captures de travail ignorés dans Git. Vérifier la copie vierge avant toute future fusion.

Le jeu est une alpha jouable, pas une production commerciale achevée. Les animations de créatures et boss image par image, les décors spécifiques à chaque salle, les tilesets détaillés, un parcours humain intégral et l’export multiplateforme figurent dans les prochaines itérations.
