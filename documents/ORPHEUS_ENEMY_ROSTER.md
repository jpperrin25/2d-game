# Roster ennemi ORPHEUS — concepts v1

Les placements ci-dessous sont des propositions cohérentes avec les biomes et les familles du GDD v1; le GDD laisse le nombre et les identités d’ennemis ouverts. Les planches sont des sources conceptuelles; leurs frames extraites sont des candidats et restent à approuver avant intégration gameplay. Chaque source garde son alpha, son hash et sa grille explicite.

| Rang | Créature | Biome proposé | Rôle narratif / gameplay | Grille | Actions (une rangée chacune) |
|---|---|---|---|---:|---|
| enemy | Nacre Mite (`nacre_mite`) | 02 Bioluminescent Jungle | Premier organisme terrestre rencontré après l’arrivée; son sac luminescent est lisible comme point faible. | 4×5 | idle, move, attack, hurt, death |
| enemy | Glasswing Drifter (`glasswing_drifter`) | 02 Bioluminescent Jungle / 04 Cavernes profondes | Prédateur volant qui donne une menace verticale dans les passages organiques. | 4×5 | idle, move, attack, hurt, death |
| enemy | Trench Siphon (`trench_siphon`) | 05 Réseau aquatique | Organisme aquatique attiré par les flux d’énergie; silhouette serpentine adaptée aux couloirs immergés. | 4×5 | idle, move, attack, hurt, death |
| enemy | ORPHEUS Sentinel (`orpheus_sentinel`) | 03 Complexe industriel | Drone de maintenance reconverti en défense automatique après la rupture des communications. | 4×5 | idle, move, attack, hurt, death |
| enemy prototype | Nacre Weaver (`nacre_weaver`) | 04 Cavernes profondes | Araignée territoriale qui protège un passage de capacité. Concept arachnide non canonique; ne récompense pas Morph Ball. | 4×6 | idle, move, web_attack, pounce, stagger, death |
| enemy prototype | Cryo Warden (`cryo_warden`) | 06 Région cryogénique | Prototype d’ennemi mécanique cryogénique; aucun boss canon ni récompense de capacité attribués. | 4×6 | idle, move, beam_attack, slam, phase_overload, death |
| enemy prototype | Resonant Heart (`resonant_heart`) | 07 Cœur énergétique / 08 Sanctuaire ancien | Prototype d’organisme énergétique non canonique; l’identité du boss final est décrite dans ORPHEUS_BOSS_DESIGN.md. | 4×6 | idle, drift, pulse_attack, tendril_sweep, phase_vulnerability, death |

## Ancrages narratifs

- La Nacre Weaver reste un prototype d’ennemi arachnide. Le boss canon Morph Ball est Kérak, l’Aranéide-7; voir `ORPHEUS_BOSS_DESIGN.md`.
- Le Cryo Warden reste un prototype d’ennemi mécanique cryogénique; le boss de l’armure/protection froide est une piste future séparée.
- Le Resonant Heart est un prototype d’ennemi. Le boss final canon est L’Écho sans réponse, dont le design conserve l’ambiguïté du Réseau.
- La palette s’appuie sur les contrastes lisibles du jeu (contours sombres, cyan/vert lumineux, accents ambre) sans copier les créatures de la planche de référence.

## Extraction

Chaque config `enemy_<id>_<animation>.json` pointe vers les quatre cellules d’une rangée. Les frames communes sont prévues en 64×64; les miniboss en 128×128; le boss en 192×192. Le pipeline écrit ensuite sous `assets/sprites/enemies/<id>/<animation>/`, avec contact sheet, spritesheet, GIF, manifeste, rapport et sauvegarde comme pour le joueur. Les 38 rangées ont été extraites en 152 frames RGBA, avec 38 spritesheets par animation, 38 contact sheets, 38 GIFs, manifests et rapports. Les contacts de contrôle ont été revus; l’approbation finale de l’art et son intégration gameplay restent à faire.
