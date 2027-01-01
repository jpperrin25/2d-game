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

## Mise à jour V2.1 — exploration et rendu

- 122 assertions moteur, 44 assertions d’interface/récit, 29 assertions SceneDepth, 6 tests du monde et 5 tests des assets : **206 vérifications réussies**. Aucun échec. La recette vérifie notamment les échelles dans quatre biomes, le passage du gouffre D04 (530 px en deux étapes de filin magnétique), la portée et la collision du filin, la reprise des sauvegardes antérieures, les secrets du radar et les trois états de menu.
- 14 assets de profondeur, trois niveaux de scène, brume, faux rayons et particules, option décors essentiels/enrichis. Ce sont des techniques 2D légères, inspirées de la démarche du Reel Denis Holc (https://www.instagram.com/reel/DhbFapateJF/) et non un portage de son jeu 3D. Neuf poses originales du héros; vingt indices visuels/narratifs. Les décors n'affectent pas les hitboxes.
- 13 captures du moteur 1280 × 720, dont le menu, la pause, Game Over et une comparaison de la même vue du Nacre. États de progression préparés pour la recette, pas de playthrough humain continu.
- Export Web Godot officiel 4.8 non-threaded : archive modèles SHA256 b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78 vérifiée. Le paquet inclut `world.json`, la version compilée et les assets (environ 38 MiB). L’export s’exécute réellement localement dans Chromium WebGL2; essai du menu, déplacement, saut, pause et intégration dans le portfolio. Les sauvegardes sont locales au navigateur. Pas de serveur de simulation, multijoueur, compte ni télémétrie de jeu.
- Le jeu reste une alpha jouable. Aucun benchmark sur différentes machines, aucun test iOS de gameplay ni manette physique, et pas de playthrough humain intégral.
