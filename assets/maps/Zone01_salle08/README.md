# Zone01_salle08

Salle prévue : **Palier des ascenseurs**.

- Référence d’ambiance : [`A08_visual_reference_v002.png`](../../visuals/production/Zone01/rooms/Zone01_salle08/concept/A08_visual_reference_v002.png)
- Plan de platforming : [`A08_platforming_layout_v003.png`](./A08_platforming_layout_v003.png)
- Coordonnées exactes (JSON) : `../../visuals/production/Zone01/rooms/Zone01_salle08/gameplay/A08_platforming_layout_v004.json`
- Dimensions prévues : **monumentale verticale — 32 × 56 tuiles** de 16 px.
- Échelles : 1; trappes/chutes : 1; portes locales : 0.

La référence d’ambiance n’est pas une planche de sprites. Les lots de décor et la carte Tiled sont préparés à partir des modules extraits, dans des versions séparées.

## Assets placés / disponibles

- Terrain et échelles : modules communs `assets/tilesets/production/Zone01/` (voir `ZONE01_SHARED_ASSET_KIT_v001.json`).
- Props et terminaux : mêmes modules communs; détails par lot dans `assets/visuals/production/Zone01/rooms/Zone01_salle08/lots/`.
- Les cartes TMX utilisent les tuiles terrain, les échelles et, pour A07–A09, le terminal/ascenseur. Les planches de référence restent dans leurs dossiers de source et ne sont pas modifiées.
- Ascenseur A08 ↔ A09 : `vertical_platforming/A08_A09_elevator_transfer_v001.json` décrit panneaux, points d’embarquement/arrivée et aller-retour.

- C10 ascenseur retour A08 ↔ A03 : stations et points de départ/arrivée placés; interaction et trajet restent à intégrer dans le runtime.

## Parcours et capacités

La route principale est prévue pour course, saut simple et échelles. Aucune sortie principale ne demande la Morph Ball ni le double saut. Les détours de capacité sont optionnels et repérés comme `AbilityGate` dans Tiled. Les amplitudes sont estimées depuis les constantes actuelles du joueur; collisions et trajectoires devront être confirmées une fois la physique reliée.

## Architecture Tiled v005

Le fond plein cadre [`a08_room_backdrop_v001.png`](../../visuals/production/Zone01/rooms/Zone01_salle08/lots/Lot02_Parallax/a08_room_backdrop_v001.png) reprend la composition de A01 aux dimensions exactes (512 × 896 px). Le TMX sépare `Background — Far Scene`, `Background — Architecture`, `Ground`, `Structures`, `Ladders`, `Details`, `Gameplay`, `AnimatedProps` et le groupe `Collision` masqué. Les trous du parcours restent des ouvertures transparentes; les collisions ne sont pas dessinées dans le fond. Ouvrir la carte et confirmer la lecture visuelle dans Tiled.


## Porte et parcours — révision v005

Les ouvertures et sprites de porte sont centrés ensemble; pour les salles reliées par une porte latérale, le centre est à la même hauteur au-dessus du sol. Les portes hautes/basses utilisent un déclencheur placé sur le bon bord avec une zone d’approche de 5 tuiles. Le groupe `Collision` est masqué dans Tiled comme sur A01; les collisions d’ascenseur suivent l’objet animé correspondant. Les labels gris visibles sur tes captures sont des aides de l’éditeur Tiled, pas des éléments dessinés dans le jeu.
