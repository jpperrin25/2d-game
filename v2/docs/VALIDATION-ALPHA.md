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

## Mise à jour V2.2 — campagne, phases de combat et ergonomie

- 450 vérifications automatisées réussies : 121 moteur, 44 exploration/interface, 29 profondeur, 19 objectifs/route, 9 tactile, 44 tunnels Morphose, 160 scénarios de boss et ennemis, 13 sorties d'échelle, 6 monde et 5 assets.
- Six tunnels réellement traversés debout (refus), compacté (passage aller/retour) ; la remise debout sous plafond est bloquée. Test d’intégration de Kérak avant obtention du pouvoir. Cinq boss, trois tiers et quinze patterns avec anticipation, attaque, récupération et mutation. Les ennemis morts deviennent invisibles immédiatement et ne peuvent plus infliger de dégâts de contact.
- Sorties latérales d’échelles contrôlées par les collisions, sans téléportation ni saut obligatoire ; tests des obstacles et absence de plateforme.
- Guidage de treize objectifs, quatre actes, journal de transmissions et itinéraire des accès réellement ouverts. Tableau des commandes et interface tactile multi-touch.
- Recette native avec entrées simulées et états de progression préparés, sauvegardes isolées. Les captures sont des vues du moteur ; aucun playthrough humain intégral ou mesure de performances, et aucun appareil iOS physique testé.


## V2.3 — retours de jeu, pouvoirs et enquête

- **751 vérifications automatisées réussies**, zéro échec : 126 moteur, 44 exploration/interface, 29 profondeur, 21 objectifs/route, 9 tactile, 44 conduits, 160 scénarios de boss, 13 échelles, 7 clavier logique, 44 canon/morphose, 121 ennemis ordinaires, 69 indices/portes, 20 traversées physiques, 32 signatures des boss, 7 monde et 5 assets.
- Le retour utilisateur en B02 a exposé le décalage entre code physique QWERTY et M français. Le premier test échouait quatre fois avant correction ; sept contrôles réels d'événements clavier passent après correction.
- Le canon tire depuis la bouche visible, avec recul et flash, en quatre directions ; les assertions vérifient également des impacts sur deux ennemis ordinaires au sol. La morphose est une sphère blindée originale en rotation, compatible avec les plafonds de 30–32 unités.
- Les sept familles ordinaires ont des attaques distinctes et les cinq gardiens préfigurent leurs pouvoirs : rebonds d'Aeralith, compression basse de Kérak, coque cryostable d'Iskra, attraction magnétique et impact de Basalte, charge résonante de l'Écho. La fissure de Basalte est un effet temporaire, non une destruction permanente de la scène.
- Progression : 15 objectifs, quatre biomes et 20 salles, 20 archives, quatre secrets à indices et quatre extensions PV. Les parcours frais A04/A05, le portail de B01 et la galerie de C04 avant Basalte sont testés par de vraies entrées de déplacement, saut, échelle et interaction ; combat isolé pour ces scénarios. Le passage B05 de C01 est déplacé sur une terrasse distincte : C02 et B05 distants de 367 unités, minimum de 231,5 unités entre portes dans toute la campagne. D01 réduit à trois sorties, D03 devient une découverte directement depuis D04, C05 retourne vers C03, C02 ne retourne que vers C01 avant le parcours thermique. Le test vérifie les 20 salles connectées et les allers-retours après déverrouillage, notamment le balcon de D04. Les anciennes sauvegardes restent compatibles.
- 20 captures 1280 × 720 du moteur, dont la sphère, le tir et le signal d'attaque ordinaire. Les vues de recette initialisent des états de progression représentatifs : elles ne constituent pas une partie complète filmée.
- La difficulté, la lisibilité subjective, la compatibilité Safari/iPhone physique et le playtest intégral restent à vérifier avec un joueur.
