# A02 — Sas de contrôle

**Rôle :** Sas d’accès et décontamination.  
**Liaisons prévues :** A01 ↔ A03.

- Planche source intégrale : [`concept/A02_concept_source_v001.png`](concept/A02_concept_source_v001.png)
- Aperçu de travail : [`concept/A02_visual_reference_v001.png`](concept/A02_visual_reference_v001.png)
- Manifeste : [`room_manifest.json`](room_manifest.json)

## Revue finale des portes

- Planche de revue visuelle + platforming v006 : [`A02_visual_platforming_review_v006.png`](concept/A02_visual_platforming_review_v006.png) — référence v001, layout v003 et assemblage Tiled v006.
Les portes sont appuyées sur toute leur largeur par un sol ou un palier de collision; voir le rapport global [`ZONE01_DOOR_SUPPORT_AUDIT_v008.json`](../../ZONE01_DOOR_SUPPORT_AUDIT_v008.json).

## Lots préparés

- [`Lot 1 — Terrain et architecture`](lots/Lot01_Terrain/README.md) — plancher de sas, murs blindés, encadrement double porte, bordures de vitre, bandes de seuil
- [`Lot 2 — Profondeur et parallaxe`](lots/Lot02_Parallax/README.md) — couloir distant derrière vitre, traces violettes contenues, sas en couches, reflets de verre
- [`Lot 3 — Objets et machines`](lots/Lot03_Objects_Machines/README.md) — portes pressurisées, lecteur d’accès, clavier industriel, voyant de contrôle
- [`Lot 4 — Avant-plan et immersion`](lots/Lot04_Foreground_Immersion/README.md) — conduits plafond, voyants ambre, vapeur de décontamination, reflets cyan

Les quatre lots sont documentés mais en attente : le plan de platforming doit être validé avant extraction. Aucun sprite extrait n’est encore déclaré prêt pour le jeu. La référence n’inclut aucun personnage ni ennemi.

## Capacités de départ

La route principale de A02 est conçue pour course, saut simple et échelles; ni la Morph Ball ni le double saut ne sont requis pour atteindre les sorties principales. Les détours optionnels marqués dans Tiled demandent l’amélioration indiquée. Référence des amplitudes estimées et limites de vérification : `../../visuals/production/Zone01/STARTING_ABILITY_PLATFORMING_REVIEW_v001.json`.
