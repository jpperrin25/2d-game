# Zone01_salle10

Salle prévue : **Seuil des cavités**.

- Visuel autonome sas → cavités : [`A10_transition_visual_standalone_v002.png`](./A10_transition_visual_standalone_v002.png) — copie fidèle de la référence de production v002; source conservée.
- Planche de revue : [`A10_visual_platforming_review_v009.png`](../../visuals/production/Zone01/rooms/Zone01_salle10/concept/A10_visual_platforming_review_v009.png) — référence A10, parcours v005 et assemblage Tiled v008.
- Référence d’ambiance : [`A10_visual_reference_v002.png`](../../visuals/production/Zone01/rooms/Zone01_salle10/concept/A10_visual_reference_v002.png)
- Plan de platforming : [`A10_platforming_layout_v005.png`](./A10_platforming_layout_v005.png)
- Coordonnées exactes (JSON) : `../../visuals/production/Zone01/rooms/Zone01_salle10/gameplay/A10_platforming_layout_v005.json`
- Dimensions prévues : **moyenne de transition — 48 × 28 tuiles** de 16 px.
- Échelles : 1; trappes/chutes : 1; portes locales : 0.

La référence d’ambiance n’est pas une planche de sprites. Les lots de décor et la carte Tiled sont préparés à partir des modules extraits, dans des versions séparées.

## Assets placés / disponibles

- Terrain et échelles : modules communs `assets/tilesets/production/Zone01/` (voir `ZONE01_SHARED_ASSET_KIT_v001.json`).
- Props et terminaux : mêmes modules communs; détails par lot dans `assets/visuals/production/Zone01/rooms/Zone01_salle10/lots/`.
- Les cartes TMX utilisent les tuiles terrain, les échelles et, pour A07–A09, le terminal/ascenseur. Les planches de référence restent dans leurs dossiers de source et ne sont pas modifiées.

## Parcours et capacités

La route principale est prévue pour course, saut simple et échelles. Aucune sortie principale ne demande la Morph Ball ni le double saut. Les détours de capacité sont optionnels et repérés comme `AbilityGate` dans Tiled. Les amplitudes sont estimées depuis les constantes actuelles du joueur; collisions et trajectoires devront être confirmées une fois la physique reliée.

## Architecture Tiled v005

Le fond plein cadre [`a10_room_backdrop_v001.png`](../../visuals/production/Zone01/rooms/Zone01_salle10/lots/Lot02_Parallax/a10_room_backdrop_v001.png) reprend la composition de A01 aux dimensions exactes (768 × 448 px). Le TMX sépare `Background — Far Scene`, `Background — Architecture`, `Ground`, `Structures`, `Ladders`, `Details`, `Gameplay`, `AnimatedProps` et le groupe `Collision` masqué. Les trous du parcours restent des ouvertures transparentes; les collisions ne sont pas dessinées dans le fond. Ouvrir la carte et confirmer la lecture visuelle dans Tiled.


## Porte et parcours — révision v005

Les ouvertures et sprites de porte sont centrés ensemble; pour les salles reliées par une porte latérale, le centre est à la même hauteur au-dessus du sol. Les portes hautes/basses utilisent un déclencheur placé sur le bon bord avec une zone d’approche de 5 tuiles. Le groupe `Collision` est masqué dans Tiled comme sur A01; les collisions d’ascenseur suivent l’objet animé correspondant. Les labels gris visibles sur tes captures sont des aides de l’éditeur Tiled, pas des éléments dessinés dans le jeu.


## Transition vers Zone B — révision v007

Cette ancienne révision décrivait une chute ouverte vers Zone B; elle est remplacée par l’arche à droite et l’objet `Exit_2_right` dans la révision v008 ci-dessous. Le sas latéral vers A09 reste mécanique.


## Référence intégrée et arche Zone B — v008

La couche `Background — Architecture A10` reprend la référence A10 v001 : baie industrielle à gauche, grande arche ouverte vers la caverne à droite. Les plateformes côté caverne passent progressivement de l’acier aux corniches rocheuses, avec racines violettes et points cyan; les collisions et trous du parcours sont conservés. L’entrée Zone B se fait par `Exit_2_right` avec fondu noir et barre de chargement prévue; aucune porte mécanique ne masque l’arche. Le retour depuis Zone B utilisera une sortie de grotte fracturée sur son mur gauche et arrivera à `A10_FromZoneB_Return`. Contrat : [`A10_ZONEB_GATE_HANDOFF_v001.json`](../../visuals/production/Zone01/rooms/Zone01_salle10/gameplay/A10_ZONEB_GATE_HANDOFF_v001.json). La carte et les visuels sont préparés pour revue; le transfert runtime et la barre restent à relier/tester en jeu.
