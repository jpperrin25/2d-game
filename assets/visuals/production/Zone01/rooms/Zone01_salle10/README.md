# A10 — Seuil des cavités

**Rôle :** Transition métal → premier réseau organique Zone B.  
**Liaisons prévues :** A09 ↔ A10 ↔ Zone B.

- Planche source intégrale : [`concept/A10_concept_source_v001.png`](concept/A10_concept_source_v001.png)
- Aperçu de travail : [`concept/A10_visual_reference_v001.png`](concept/A10_visual_reference_v001.png)
- Manifeste : [`room_manifest.json`](room_manifest.json)

## Visuel autonome de transition

- Visuel autonome sas → cavités v002 : [`A10_transition_visual_standalone_v002.png`](../../../../../maps/Zone01_salle10/A10_transition_visual_standalone_v002.png) — fichier séparé pour reprendre la transition dans Render.
- Planche dédiée v009 : [`A10_visual_platforming_review_v009.png`](concept/A10_visual_platforming_review_v009.png) — référence + parcours v005 + assemblage Tiled v008.
La composition source reste inchangée; cette planche est destinée à la revue séparée de A10. L’arche ouverte à droite mène à Zone B via un fondu noir et un écran de chargement avec barre; le passage à gauche vers A09 conserve son sas mécanique.

## Revue finale des portes

- Planche de revue visuelle + platforming v006 : [`A10_visual_platforming_review_v006.png`](concept/A10_visual_platforming_review_v006.png) — référence v001, layout v003 et assemblage Tiled v006.
Les portes sont appuyées sur toute leur largeur par un sol ou un palier de collision; voir le rapport global [`ZONE01_DOOR_SUPPORT_AUDIT_v008.json`](../../ZONE01_DOOR_SUPPORT_AUDIT_v008.json).

## Lots préparés

- [`Lot 1 — Terrain et architecture`](lots/Lot01_Terrain/README.md) — sol et seuil métal/roche, cadre du sas, morceaux de blindage, rebords de membranes
- [`Lot 2 — Profondeur et parallaxe`](lots/Lot02_Parallax/README.md) — cavité lointaine, silhouettes de racines, profondeur bleue et violette, brume de grotte
- [`Lot 3 — Objets et machines`](lots/Lot03_Objects_Machines/README.md) — verrou de sas, capteurs environnementaux, dernier terminal de contrôle
- [`Lot 4 — Avant-plan et immersion`](lots/Lot04_Foreground_Immersion/README.md) — racines bioluminescentes, membranes, spores lumineuses, câbles mêlés à des filaments

Les quatre lots sont documentés mais en attente : le plan de platforming doit être validé avant extraction. Aucun sprite extrait n’est encore déclaré prêt pour le jeu. La référence n’inclut aucun personnage ni ennemi.

## Capacités de départ

La route principale de A10 est conçue pour course, saut simple et échelles; ni la Morph Ball ni le double saut ne sont requis pour atteindre les sorties principales. Les détours optionnels marqués dans Tiled demandent l’amélioration indiquée. Référence des amplitudes estimées et limites de vérification : `../../visuals/production/Zone01/STARTING_ABILITY_PLATFORMING_REVIEW_v001.json`.


## Arche cavité et plateformes organiques — v008

Le décor intégré reprend la référence A10 v001 avec l’ouverture de cavité visible en jeu. Les lèvres des plateformes côté caverne changent progressivement de l’acier vers la roche sombre, les racines violettes et les points cyan; elles restent des sprites visuels posés sur les collisions du parcours v003. La sortie Zone B est le passage ouvert à droite avec fondu noir et barre de chargement; le futur retour depuis Zone B utilisera une sortie de grotte fracturée sur son mur gauche et reviendra sur `A10_FromZoneB_Return`.
