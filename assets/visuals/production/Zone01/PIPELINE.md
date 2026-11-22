# ORPHEUS Zone 1 — production pipeline

## Verrou artistique

On reprend la DA des cinq planches : métal acier bleu/bleu-gris, signalétique et sécurité orange/ambre, lumières alimentées cyan, contraste sombre et pixel art modulaire. La DA de Zone 1 ne change pas en cours de route. Le rouge d’alerte reste réservé à une variante explicitement prévue; les violets/organismes du Lot 4 restent hors Zone 1 sauf demande précise.

## Échelle cible

- Grille : 16 × 16 px par tuile.
- A01 : 48 × 20 tuiles = 768 × 320 pixels logiques; la caméra montre une fenêtre logique de 512 × 320 et suit le joueur horizontalement.
- Jeu : fenêtre 1024 × 640 pixels avec vue logique 512 × 320 (échelle 2×).
- Tout sprite de décor garde ses dimensions natives en multiples de 16; une animation est une suite de frames identiques, pas une image de présentation redimensionnée.

## Lecture des cinq références

1. **Lot 1 — terrain industriel :** panneaux de sol, plate-formes, murs, angles/raccords, supports, grilles, portes, éclairages et modules décoratifs. La planche de 1536 × 1024 est une présentation; son quadrillage déclaré ne rend pas ses miniatures exportables telles quelles.
2. **Lot 2 — parallaxe :** ciel/ambiance, reliefs lointains, silhouette de station, détails intermédiaires et décor proche. Le fond A01 v002 est une composition complète de salle en 768 × 320. La capsule, le terminal et la vapeur restent des sprites séparés et animés; l’ancien panorama et ses couches restent conservés.
3. **Lot 3 — objets/interactifs :** sas, consoles/terminaux, caisses, machines, ascenseurs, clés, panneaux, voyants. Les animations de porte montrent quatre états/clips avec quatre frames chacun.
4. **Lot 4 — premier plan/immersion :** câbles, tuyaux, poutres, débris, éclairages volumétriques, vapeur/particules et végétation. Pour Zone 1, priorité aux éléments industriels; garder les éléments biologiques de côté.
5. **Blueprint Zone A/A01 :** guide de composition, entrée à gauche, sortie A02 à droite, sol/plateformes, terminal et couches. Il ne remplace pas le vrai quadrillage Tiled.

## Lots prévus par salle

- Les concepts A02–A10 sont rangés sous `rooms/Zone01_salleXX/`; les blockouts de platforming A01–A10 sont rangés dans `gameplay/`.
- Chaque salle A02–A10 possède `Lot01_Terrain`, `Lot02_Parallax`, `Lot03_Objects_Machines` et `Lot04_Foreground_Immersion`, avec un `extraction_plan.json` propre à la salle; les plans restent en attente du layout approuvé.
- Les concepts bruts restent archivés inchangés. Les aperçus 768 × 320 ne sont que des guides de composition; ne pas les importer comme assets validés.
- A07 est la salle des machines : son terminal de lot 3 doit rétablir l’accès aux ascenseurs; les états lumineux et câbles associés relèvent du lot 4.
- Aucun personnage ou ennemi n’est produit dans ce lot de préparation.

## Fabrication d’une pièce

1. Choisir une pièce et sa taille logique dans le manifeste `asset_manifest.json`.
2. Produire l’illustration d’après les références pertinentes, sans titres, cadres, texte parasite ou éléments d’une autre palette.
3. Normaliser au format cible sans déformer : PNG RGBA transparent pour props/tiles, PNG opaque pour ciel. Pour les sprites animés, garder une grille régulière et noter taille de frame, nombre et ordre des frames dans un JSON voisin.
4. Générer un aperçu agrandi au multiple entier (×4 ou ×8) et vérifier alpha, dimensions, alignement 16 px, répétition des bords, cohérence de palette et silhouette à taille réelle.
5. Écrire dans le bon dossier en versionnant (`v001`, `v002`), enregistrer source, dimensions, empreinte et statut. Ne pas écraser un asset accepté.
6. Ajouter les pièces validées au tileset Tiled, puis composer A01 après le feu de l’utilisateur. Conserver les couches guide cachées quand un fond composé est utilisé.
7. Quand toutes les pièces d’A01 sont approuvées, l’utilisateur dira **« feu »**. À ce moment seulement, assembler la salle une fois dans Tiled et définir les collisions/objets sur leurs couches.

## Arborescence de production

- `assets/tilesets/production/Zone01/terrain/` — atlas 16 × 16 et TSX.
- `assets/tilesets/production/Zone01/props/` — pièces statiques de décor compatibles Tiled.
- `assets/visuals/production/Zone01/backgrounds/` — couches de parallaxe et fonds de salle versionnés en 768 × 320 pour A01.
- `assets/visuals/production/Zone01/foreground/` — overlays proches transparents.
- `assets/visuals/production/Zone01/effects/` — lumières, fumées et effets.
- `assets/sprites/zone1/animations/` — feuilles de frames pour LibGDX.
- `assets/visuals/production/Zone01/asset_manifest.json` — inventaire, tailles et statuts.

Le premier extrait `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.png` reste une expérience et n’est pas réutilisé comme production.

## Current production checkpoint

- Nine visual mood concepts A02–A10 are archived. Platforming geometry comes first: room and corridor layouts A01–A10 are reviewed before extracting any lot.

- A01 is 48 × 20 tiles (768 × 320 px), with a 512 × 320 logical camera view at 2× display scale. The camera follows the player horizontally.
- The first-launch scene plays a four-frame one-shot wake-capsule animation, emits a brief steam puff, reveals the existing player sprite and scripts a short walk-out. The capsule remains open after the scene and on later launches.
- Existing player sprites are reused without modification; no new character or enemy sprite has been produced.
- A01 uses the composed v002 room backdrop with a large exterior window, ceiling cables and bioluminescent detail; capsule, terminal and steam remain separate sprites. Original tile guides are hidden to avoid the repetitive checkerboard look. Collision shapes remain on a separate hidden TMX group.
- Capsule frames are 96 × 128 px, exported individually plus a 384 × 128 horizontal strip, TSX animation and JSON metadata. The source sheet is archived separately for re-extraction.
- The new v002 room backdrop is a versioned addition. Earlier A01 backgrounds, cable layers and references remain unchanged.
- The TMX and assets are in draft review; visual and Tiled application review remains the checkpoint before further room production. A01 has no enemy.

## Préparation du platforming vertical

Les layouts v002 marquent les échelles, les chutes, les trappes et les portes hautes/basses. Les specs de sprites destinées à la conversation dédiée sont dans `MAP_INTERACTION_SPRITE_BRIEF_FOR_SPRITE_CHAT.md`; ce dossier de map ne modifie pas les images joueur. Vérifier vitesse d’échelle, chute, collisions et portée d’interaction dans le jeu avant de figer les lots.

## Ambiances et transitions à valider

Les planches A02–A10 sont sous `rooms/Zone01_salleXX/concept/*_visual_reference_v002.png`; leur planche commune est `Zone01_A02-A10_concepts_v002.png`. Les passages automatiques, sas, seuils ouverts et ascenseurs sont décrits dans `ZONE01_TRANSITIONS.md` et `ZONE01_TRANSITIONS_v001.json`. Ces images restent des références de composition; les lots et sprites viennent après validation.


## Architecture A02–A10 — brouillon v005

Les salles A02–A10 reprennent maintenant la pile lisible d’A01 : image `Background — Far Scene`, image `Background — Architecture` plein cadre, tuiles `Ground`, `Structures`, `Ladders`, `Details`, groupes `Gameplay` et `AnimatedProps`, puis `Collision` masqué. Les arrière-plans sont aux dimensions exactes des cartes et restent sans collision; les passages dans le sol sont transparents pour conserver les trous du parcours. L’aperçu `Zone01_TMX_assembly_preview_v007.png` est une revue de composition, pas une validation finale. Tiled doit encore être ouvert sur le poste utilisateur et le déplacement testé dans le jeu.


## Révision portes et gameplay — v005

Les sprites de porte sont centrés sur leur volume de transition; les sorties verticales ont leur déclencheur du côté haut/bas correspondant, avec une profondeur d’approche de 5 tuiles. Les portes de chaque connexion horizontale partagent leur hauteur au-dessus du plancher. Les plateformes d’ascenseur ont un volume `OneWayMovingPlatform` dans `Collision` et la propriété `follows_object`. L’échelle et le palier supérieur d’A08 ferment l’accès sans saut amélioré; les points de trajectoire d’A10 respectent la portée du saut simple. Les plateformes s’arrêtent avant les seuils quand un chevauchement gênait l’entrée; A04 aligne sa chute sur le puits; A10 aligne son accès Zone B avec le fossé central. Les coordonnées restent à confirmer dans Tiled et dans le runtime de collision.


### A10 — grande arche vers Zone B

L’objet `Exit_2_right` mène depuis la grande arche ouverte à Zone B; il déclenche le fondu noir et l’écran de chargement avec barre. Aucun sas mécanique ne masque l’arche; le sas latéral A10↔A09 reste en place. Le futur retour depuis Zone B se fera par une brèche de grotte dans le mur gauche et arrivera à `A10_FromZoneB_Return`. L’assemblage actualisé est `Zone01_TMX_assembly_preview_v008.png`; le lien runtime et le test de déplacement restent à faire dans Render selon `ZONE01_RENDER_GAMEPLAY_HANDOFF_v001.md`.

### Couloirs C01–C10 — variantes et raccords v003

Les dix liaisons ont des fonds illustrés dédiés, sans blocs gris unis. Les surfaces de sol apparaissent dans le décor; leurs collisions restent cachées et séparées. Les couloirs horizontaux partagent 8 tuiles de hauteur, avec des longueurs de 10 à 22 tuiles. C03 est un escalier vitré. Les huit vrais couloirs C01–C07 et C09 ont leurs sorties jumelées aux salles, avec ancres contrôlées sur un sol ou un palier. C08/C10 réutilisent les ascenseurs et panneaux des salles déjà réalisés; les références de puits ne créent aucun deuxième système. Planche `Zone01_Corridor_TMX_preview_v003.png`; contrôle des raccords `ZONE01_CORRIDOR_CONNECTION_AUDIT_v001.json`. Le branchement de ces handoffs au code du jeu et leur validation dans Render restent à faire.
