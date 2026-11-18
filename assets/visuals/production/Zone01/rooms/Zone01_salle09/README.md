# A09 — Dépôt logistique

**Rôle :** Zone de fret, ressource facultative et dernier ravitaillement.  
**Liaisons prévues :** A08 ↔ A09 ↔ A10; niche secondaire de stockage.

- Planche source intégrale : [`concept/A09_concept_source_v001.png`](concept/A09_concept_source_v001.png)
- Aperçu de travail : [`concept/A09_visual_reference_v001.png`](concept/A09_visual_reference_v001.png)
- Manifeste : [`room_manifest.json`](room_manifest.json)

## Revue finale des portes

- Planche de revue visuelle + platforming v006 : [`A09_visual_platforming_review_v006.png`](concept/A09_visual_platforming_review_v006.png) — référence v001, layout v003 et assemblage Tiled v006.
Les portes sont appuyées sur toute leur largeur par un sol ou un palier de collision; voir le rapport global [`ZONE01_DOOR_SUPPORT_AUDIT_v008.json`](../../ZONE01_DOOR_SUPPORT_AUDIT_v008.json).

## Lots préparés

- [`Lot 1 — Terrain et architecture`](lots/Lot01_Terrain/README.md) — sol de dépôt, modules de convoyeur, rampe, rail de palan, cadres de volets
- [`Lot 2 — Profondeur et parallaxe`](lots/Lot02_Parallax/README.md) — baie de transfert extérieure, étagères de stock, profondeur du quai
- [`Lot 3 — Objets et machines`](lots/Lot03_Objects_Machines/README.md) — caisses, chariot/berceau de charge, palan, terminal de manifeste sans texte
- [`Lot 4 — Avant-plan et immersion`](lots/Lot04_Foreground_Immersion/README.md) — chaînes et câbles de palan, vapeur de convoyeur, poussière, signaux lumineux

Les quatre lots sont documentés mais en attente : le plan de platforming doit être validé avant extraction. Aucun sprite extrait n’est encore déclaré prêt pour le jeu. La référence n’inclut aucun personnage ni ennemi.

## Capacités de départ

La route principale de A09 est conçue pour course, saut simple et échelles; ni la Morph Ball ni le double saut ne sont requis pour atteindre les sorties principales. Les détours optionnels marqués dans Tiled demandent l’amélioration indiquée. Référence des amplitudes estimées et limites de vérification : `../../visuals/production/Zone01/STARTING_ABILITY_PLATFORMING_REVIEW_v001.json`.
