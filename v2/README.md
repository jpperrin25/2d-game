# ORPHEUS — Néréide-7 / Lost Signal V2.3 alpha

Reconstruction personnelle **Godot 4.8 / GDScript**, distincte de la V1 Epitech Java/LibGDX conservée sur la branche archive/v1-epitech. Moteur de rendu Compatibility, cible matériel modeste ; le HP a rendu via llvmpipe logiciel, pas de benchmark annoncé. Campagne courte originale : la station de surface, le Nacre, Cryostase et le Réseau profond. 20 salles (dont 4 secrètes), 5 rencontres de boss dont les 3 canons historiques; retour en arrière, 5 modules (dont filin magnétique), quatre clés/terminaux séparés, arsenal fictif, archives, quatre extensions PV et sauvegarde locale. La V2 alpha n'est pas une production commerciale achevée.

## Exécuter

Depuis la racine : `./v2/tools/install-godot-linux.sh` (si moteur absent), puis `./v2/tools/run.sh`. Le moteur s’installe en mode portable et le lanceur importe les classes Godot sur un checkout vierge.

- Ouvrir ce dossier `v2/` dans l'éditeur Godot 4.8 (projet `project.godot`), puis F6/F5 depuis la scène principale.
- CLI : `godot --path v2` depuis la racine du dépôt. Sur le HP, utiliser le binaire portable Godot préparé dans `~/.local/opt/orpheus-godot-4.8/`.
- Aucun plugin, aucune dépendance système additionnelle ni accès Internet en jeu. Le moteur local importe les ressources présents dans `assets/`. Les éléments visuels indisponibles ont un rendu de secours original.
- Commandes détaillées (clavier AZERTY/QWERTY et manette) dans le menu. ↑/↓ ou Z/S : grimper/descendre près d’une échelle, Espace : sauter et lâcher ; G maintenu (clic stick gauche à la manette), puis relâché : tirer le filin magnétique et conserver l’élan après déblocage.

## Architecture extensible

`data/world.json` est le registre des biomes, salles, portes, boss et terminaux. Pour ajouter une zone : ajouter une entrée de biome (nom, accent, dark, terrain) et un fond WEBP optionnel de même identifiant dans `assets/backgrounds/`; ajouter des salles à `rooms` et leurs rectangles de plateformes au format [x,y,w,h], leurs sorties réciproques, archives, objets et éventuels checkpoints. Les pièces peuvent aussi définir `floor_segments` ([x,largeur]) pour des fosses réellement ouvertes, `hazards` (kind, rect, damage) pour eau ralentissante, vapeur/pulsations intermittentes et froid protégé par le module. Une échelle facultative est décrite par `ladders: [[x, y_haut, y_bas]]` (position des pieds, espace libre le long des rails) ; un anneau magnétique par `grapple_anchors: [[x,y]]`. Le filin débloqué par Basalte sélectionne le point aérien visible le plus proche dans un rayon de 490 pixels. Les échelles et anneaux sont répartis dans les quatre biomes. Chaque sortie déclare `to,x,y,label` et éventuellement `need` (liste de flags), `mode` et `secret`. La vue de conception est 1280×720 ; chaque salle déclare sa propre taille [largeur,hauteur] et son sol y=hauteur−60. La caméra suit le joueur, avec anticipation et limites propres à chaque salle ; décalages de fond et salles verticales séparent le fond illustré de la géométrie. Une porte à hauteur peut nécessiter un double saut et une plateforme cohérente. Toute extension doit avoir une route d'entrée et de retour, et une chaîne de capacités atteignable sans softlock.

- `world_data.gd` : lecture du contrat de données.
- `run_state.gd` : pouvoirs, clés, terminaux, boss, archives, santé max, checkpoint et sérialisation.
- `player.gd` : déplacement, coyote time / jump buffer, saut variable / double, montée/descente d’échelles, filin magnétique, dash, transformation, tir & effets.
- `enemy.gd` : automates lisibles anticipation / attaque / récupération, familles et boss.
- `game.gd` : transitions, géométrie, collisions, projectiles, UI et états de campagne.
- `tests/test_world.py` : cohérence du graphe, prérequis, atteignabilité, réciprocité et identifiants.

`radar.gd` : carte circulaire de la salle, projection proportionnelle, adaptation de l’opacité près du héros. `scene_depth.gd` : trois plans de décor plus brume/rayons selon les biomes ; indépendants des collisions, activables dans les menus. `environmental_story.gd` : vingt signaux et inscriptions uniques, distincts des archives. `screen_decor.gd` : menu, pause et écran Game Over.

Le système d'écriture du monde utilise des filtres génériques : un nouveau biome est enregistré uniquement dans les données sans modifier le code des transitions, de la carte ni du chargement des ressources. Nouveaux patterns de boss avancés : extension explicite de la machine d'état ennemie.

## Tests statiques / moteur

`python3 -B v2/tests/test_world.py`

`godot --headless --path v2 --editor --import --quit`

`godot --headless --path v2 --script tests/test_runtime.gd --fixed-fps 60` — recette intégrée (clavier simulé, collisions, portes, boss par projectiles, modules, archives, sauvegarde isolée et migration, échelles et franchissement réel d’une fosse au grappin, réapparition et extension de biome).

La sauvegarde locale est gérée dans `user://orpheus-v2-campaign.json`. Les données nécessaires à la progression persistent indépendamment de l'état temporaire des ennemis, projectiles et positions.

6 frames originales de course, 1 saut, 1 atterrissage, chargées et sélectionnées selon l’état ; animations dédiées des ennemis restent à produire. La carte affiche un graphe visuel des salles et accès, sans révéler les secrets non découverts.

Quatre ambiances environnementales originales et six effets synthétiques facultatifs, volume bas et bouton V pour couper. Aucune musique commerciale.

Limites alpha : campagne compacte, géométrie à enrichir et retours joueurs à réaliser, animations image-par-image avancées et mixage audio à approfondir; la branche historique demeure intacte. Aucune reprise d'assets ou d'identité appartenant à un autre jeu.

Atlas de conception : `python3 -B v2/tools/world_report.py --output v2/docs/atlas-maps.html`. Voir [validation](docs/VALIDATION-ALPHA.md).

## Export Web

Installer les modèles officiels d’export Godot 4.8 (web_nothreads_debug.zip et web_nothreads_release.zip). Depuis le dépôt :

```bash
mkdir -p v2/build/web
godot --headless --path v2 --editor --import --quit
godot --headless --path v2 --export-release Web "$PWD/v2/build/web/index.html"
python3 -m http.server 8000 --directory v2/build/web
```

Ouvrir http://localhost:8000/ ; le preset ne requiert pas de threads/Cross-Origin-Isolation. En production servir en HTTPS avec MIME application/wasm. Le dossier build est ignoré du dépôt source ; le portfolio héberge le paquet compilé, en chargement volontaire. Sauvegardes propres à l’origine et au navigateur ; aucune synchronisation serveur ni multijoueur. Commandes tactiles multi-touch, activées automatiquement sur écran tactile ou manuellement depuis les menus. Paysage recommandé ; pas encore de playtest sur un iPhone réel ou une manette physique.

## V2.2 — campagne, combats, conduits et ergonomie

- `campaign_guide.gd` : treize objectifs dans V2.2, quatre actes et transmissions qui se débloquent selon la progression réelle. Calcul de chemin sur les portes ouvertes (BFS), radar avec cible, balises et route dorée dans l’atlas. Le journal garde les transmissions accessibles sans dévoiler les secrets.
- `morph_tunnels: [[x,largeur,hauteur_libre]]` : six passages dont le plafond est physique. L’armure debout ne passe pas ; la boule compacte passe ; la remise debout est refusée tant que le plafond l’obstrue. Les cloisons ne peuvent être franchies par un saut ou un dash debout.
- Les cinq boss possèdent trois tiers de santé et quinze attaques distinctes au total : anticipation visible, attaque, récupération et mutation. Des fenêtres permettent de contre-attaquer. La mort masque le sprite, les particules signalent la défaite et le moteur conserve les références nécessaires à l’attribution de récompense.
- Les sorties en fin d’échelle vérifient la plateforme voisine, la place disponible et la collision du personnage ; on peut avancer à gauche ou à droite sans sauter.
- Les commandes clavier sont affichées en deux colonnes depuis le menu et la pause. Le tactile peut contrôler simultanément mouvement, saut et tir et relâche les entrées en pause ou lors d'une annulation/focus perdu.


## V2.3 — retours de jeu, enquête et identité des zones

- Le clavier utilise les caractères logiques : le M imprimé fonctionne sur AZERTY comme sur QWERTY. Le test injecte de véritables événements clavier et reproduit le problème du point de vue du joueur dans B02.
- Canon articulé à partir du sprite original, pose de tir, recul et flash cohérents avec l’origine du projectile dans les quatre directions ; la sphère blindée originale pivote selon le déplacement réel. Le jeu explique quand la capacité manque ou quand le plafond empêche de se relever.
- Les gardiens démontrent leurs pouvoirs : double impulsion, compression roulante, bouclier cryostable, choc et traction magnétique, charge résonante. Les sept créatures ordinaires ont des styles distincts, un avertissement lisible, une attaque active et une récupération ; leur patrouille respecte les supports et les obstacles.
- Quinze objectifs guident désormais le parcours. Les quatre régions organisent leurs défis, indices d'enquête et gardiens de fin de zone. L’antenne de maintenance puis la galerie thermique font partie de la progression principale ; des traces facultatives renseignent les quatre chambres secrètes. Les anciens états de sauvegarde demeurent lisibles.
- Les portes sont contrôlées afin d’éviter la superposition des cibles comme en C01. Les branches redondantes ont été supprimées : D01 et C03 ont trois sorties, la crypte d’Iskra renvoie vers l’anneau, et D03 est un secret du souterrain D04. Les indices liés à des archives, les capacités et les gardiens utilisent des conditions séparées, enregistrées sans changement de schéma.
