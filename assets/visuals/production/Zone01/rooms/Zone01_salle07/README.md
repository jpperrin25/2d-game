# A07 — Salle des machines

**Rôle :** Terminal de rétablissement de l’accès aux ascenseurs.  
**Liaisons prévues :** A06 ↔ A07 ↔ A08; activation ouvre le réseau d’ascenseurs.

- Planche source intégrale : [`concept/A07_concept_source_v001.png`](concept/A07_concept_source_v001.png)
- Aperçu de travail : [`concept/A07_visual_reference_v001.png`](concept/A07_visual_reference_v001.png)
- Manifeste : [`room_manifest.json`](room_manifest.json)

## Revue finale des portes

- Planche de revue visuelle + platforming v006 : [`A07_visual_platforming_review_v006.png`](concept/A07_visual_platforming_review_v006.png) — référence v001, layout v003 et assemblage Tiled v006.
Les portes sont appuyées sur toute leur largeur par un sol ou un palier de collision; voir le rapport global [`ZONE01_DOOR_SUPPORT_AUDIT_v008.json`](../../ZONE01_DOOR_SUPPORT_AUDIT_v008.json).

## Lots préparés

- [`Lot 1 — Terrain et architecture`](lots/Lot01_Terrain/README.md) — sol de salle machine, cadre de puits, rails, bordures de plateforme, escaliers de service
- [`Lot 2 — Profondeur et parallaxe`](lots/Lot02_Parallax/README.md) — profondeur des puits, étages techniques, silhouettes lointaines de contrepoids
- [`Lot 3 — Objets et machines`](lots/Lot03_Objects_Machines/README.md) — terminal interactif d’autorisation des ascenseurs, bobines d’alimentation, treuils, relais et indicateurs hors/en service
- [`Lot 4 — Avant-plan et immersion`](lots/Lot04_Foreground_Immersion/README.md) — câbles de puissance, étincelles contrôlées, chaleur de bobine, lueurs d’état ambre → cyan

Les quatre lots sont documentés mais en attente : le plan de platforming doit être validé avant extraction. Aucun sprite extrait n’est encore déclaré prêt pour le jeu. La référence n’inclut aucun personnage ni ennemi.

## Capacités de départ

La route principale de A07 est conçue pour course, saut simple et échelles; ni la Morph Ball ni le double saut ne sont requis pour atteindre les sorties principales. Les détours optionnels marqués dans Tiled demandent l’amélioration indiquée. Référence des amplitudes estimées et limites de vérification : `../../visuals/production/Zone01/STARTING_ABILITY_PLATFORMING_REVIEW_v001.json`.
