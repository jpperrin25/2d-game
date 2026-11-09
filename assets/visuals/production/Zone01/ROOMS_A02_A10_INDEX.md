# Zone 1 — tailles et plans A01–A10 (v003)

Les visuels A02–A10 v002 sont validés comme références de direction. Les salles ont maintenant des gabarits franchement contrastés : minuscule, petite, moyenne, grandes et monumentales. Chaque layout indique sorties, plateformes, échelles, trappes, chutes et branches.

Ambiances : `Zone01_A02-A10_concepts_v002.png`  
Plan gameplay : `Zone01_A01-A10_platforming_layouts_v003.png`  
Réseau : `Zone01_connectivite_couloirs_v003.png`  
Transitions : `ZONE01_TRANSITIONS.md`

| Salle | Rôle | Classe · dimensions | Plan gameplay | Échelles · chutes · portes locales | Lots |
|---|---|---:|---|---|---|
| A01 — Sas d’arrivée | Intro calme; comprendre la salle et sortir de la capsule. | medium · 48×20 tuiles | `rooms/Zone01_salle01/gameplay/A01_platforming_layout_v003.png` | 0 · 0 · 0 | En cours de préparation par lots |
| A02 — Sas de contrôle | Première salle à étages : accès bas, porte haute et échelle de service. | tiny · 24×14 tuiles | `rooms/Zone01_salle02/gameplay/A02_platforming_layout_v003.png` | 2 · 1 · 1 | En cours de préparation par lots |
| A03 — Nœud des opérations | Hub vertical sûr : porte haute vers les archives et boucle ascenseur. | monumental · 80×32 tuiles | `rooms/Zone01_salle03/gameplay/A03_platforming_layout_v003.png` | 3 · 1 · 0 | En cours de préparation par lots |
| A04 — Archives & laboratoire | Branche verticale facultative : échelle, chute contrôlée et porte haute. | small · 28×18 tuiles | `rooms/Zone01_salle04/gameplay/A04_platforming_layout_v003.png` | 1 · 1 · 0 | En cours de préparation par lots |
| A05 — Couloir de quarantaine | Arène à deux niveaux, trous de combat et traversées par échelle. | large_wide · 64×20 tuiles | `rooms/Zone01_salle05/gameplay/A05_platforming_layout_v003.png` | 2 · 2 · 0 | En cours de préparation par lots |
| A06 — Couloir de maintenance | Parcours vertical en boucle : échelles, chute de retour et route haute facultative. | tall_medium · 36×36 tuiles | `rooms/Zone01_salle06/gameplay/A06_platforming_layout_v003.png` | 3 · 2 · 1 | En cours de préparation par lots |
| A07 — Salle des machines | Salle multi-niveaux; le contrôleur de commande restaure les ascenseurs. | large_control · 64×32 tuiles | `rooms/Zone01_salle07/gameplay/A07_platforming_layout_v003.png` | 4 · 2 · 0 | En cours de préparation par lots |
| A08 — Palier des ascenseurs | Puits vertical : plateformes alternées, échelle de secours et sorties hautes/basses. | monumental_vertical · 32×56 tuiles | `rooms/Zone01_salle08/gameplay/A08_platforming_layout_v003.png` | 1 · 1 · 0 | En cours de préparation par lots |
| A09 — Dépôt logistique | Fret à plusieurs niveaux : descente par trappes, échelles et cache haute. | monumental_wide · 80×24 tuiles | `rooms/Zone01_salle09/gameplay/A09_platforming_layout_v003.png` | 3 · 3 · 0 | En cours de préparation par lots |
| A10 — Seuil des cavités | Transition depuis la grande arche ouverte à droite vers Zone B; parcours de l’acier aux corniches rocheuses. | medium_transition · 48×28 tuiles | `rooms/Zone01_salle10/gameplay/A10_platforming_layout_v005.png` | 1 · 1 · 0 | Décor et carte préparés; transfert runtime à tester |

## Capacités de départ et clés

Les layouts détaillés v004 sont référencés dans chaque dossier de salle. La route principale est dessinée pour la course, le saut simple et les échelles; la Morph Ball et le double saut n’ouvrent que des détours facultatifs. La carte de sécurité A est placée sur le parcours principal d’A02; le terminal A07 la vérifie avant d’alimenter le réseau d’ascenseurs. Voir `STARTING_ABILITY_PLATFORMING_REVIEW_v001.json` pour les amplitudes cinématiques et les limites de validation.

## Ascenseur A08 ↔ A09

Le réseau comporte la ligne fret C08 entre A08 et A09 et le raccourci C10 entre A08 et A03. Chaque extrémité possède son panneau d’appel, son point d’embarquement et son point d’arrivée; le terminal A07 alimente le réseau. Les panneaux réutilisent l’animation d’interaction déjà présente pour les armures normale et glace. Le contrat est dans `assets/maps/vertical_platforming/A08_A09_elevator_transfer_v001.json`.

Les cartes de couloir v002 adoptent une hauteur commune de 8 tuiles pour les trajets horizontaux, avec des longueurs différentes de 10 à 22 tuiles. Les escaliers et ascenseurs sont des passages verticaux de 8 tuiles de large avec hauteurs adaptées. Chaque liaison a maintenant un décor propre et des objets de transition explicites. Vérifier les raccords et le mouvement réel dans le runtime avant d’approuver les maps comme finales.

## Assemblage Tiled — portes et platforming v008

Les cartes A02–A10 sont créées dans `assets/maps/Zone01_salleXX/AXX.tmx`. Les images de fond sont calées sur (0,0), comme A01; le cadre de baie v002 reprend son soubassement et ses bordures. Elles posent les sols et plateformes avec l’atlas, les échelles, les lèvres, les portes automatiques et les props communs. Chaque salle suit maintenant la hiérarchie d’A01 : scène lointaine et architecture plein cadre à l’origine (0,0), calques `Ground`, `Structures`, `Ladders`, `Details`, groupes `Gameplay`, `AnimatedProps`, puis groupe `Collision` masqué. Le fond architectural RGBA épouse exactement la taille de la salle; ses découpes laissent visibles le sol modulaire et les trous du parcours. Les sprites de porte et leurs zones de transition sont centrés ensemble; les sorties haut/bas sont bien sur le bord correspondant, et les ouvertures horizontales reliées ont le même niveau. A07→A08 reste verrouillé par `elevator_power`; C08 (A08↔A09) et C10 (A08↔A03) gardent stations et repères de départ/arrivée. L’aperçu d’assemblage est `Zone01_TMX_assembly_preview_v008.png`. Les ouvertures latérales des salles reliées partagent maintenant la même hauteur. Les portes du haut et du bas ont leur déclencheur sur le bon bord, leur axe centré sur le sprite et une zone d’approche de cinq tuiles. Les collisions des ascenseurs suivent leur sprite animé. A08 possède une échelle continue reliée aux plateformes et un palier d’accès sous la trappe haute; A02, A04 et A07 dégagent les plateformes des seuils. A10 aboutit à l’arche Zone B avec un écran de chargement prévu; la contre-sortie dans Zone B reste à bâtir. Les interactions et transferts doivent encore être reliés au runtime.


**Couloirs et liaisons Tiled — v003 :** les dix décors de liaison sont préparés sous `assets/maps/Zone01_couloirs/`. Les huit couloirs jouables C01–C07 et C09 ont leurs deux sorties raccordées aux salles par `connector_map` et des ancres d’arrivée posées sur collision. Les horizontaux font 8 tuiles de haut, avec longueurs de 10 à 22 tuiles. C03 est l’escalier vitré des archives. C08/C10 sont des références visuelles de puits; les ascenseurs jouables restent ceux déjà définis dans A08/A09 et A08/A03, sans plateforme ni panneau supplémentaire. Voir `Zone01_Corridor_TMX_preview_v003.png` et `ZONE01_CORRIDOR_CONNECTION_AUDIT_v001.json`. Le runtime doit encore lire ces liens et appliquer fondu, interaction et placement du joueur.

Le Lot 2 contient une scène lointaine et un fond architectural complet par salle, aux dimensions exactes et sans collision. La planche `Zone01_TMX_assembly_preview_v008.png` les montre avec les plateformes, échelles et éléments déjà placés. Les routes principales sont prévues pour les capacités de départ; aucun morph ni double saut n’est requis. Les détours verrouillés sont listés dans `STARTING_ABILITY_PLATFORMING_REVIEW_v001.json`. Les dessins et le mouvement restent à valider dans Tiled et en jeu.


## Revue visuelle et appui des portes — v008

Chaque salle A02–A10 dispose d’une planche de revue réunissant sa référence, son layout et l’assemblage Tiled. La planche A10 v009 montre les corniches qui passent de l’acier à la roche et l’arche ouverte vers Zone B; l’entrée déclenchera un écran noir avec barre de chargement. Les portes mécaniques consignées dans [`ZONE01_DOOR_SUPPORT_AUDIT_v008.json`](ZONE01_DOOR_SUPPORT_AUDIT_v008.json) sont posées sur leur appui. Le retour depuis Zone B est défini par une brèche sur le mur gauche de cette zone et l’ancre `A10_FromZoneB_Return`; la carte Zone B et le raccord runtime restent à produire et tester. Une revue visuelle dans Tiled et un essai de déplacement dans le jeu restent nécessaires avant validation finale du gameplay.


## Reprise des essais de gameplay

Les cartes sont prêtes pour une passe de test de déplacement et de transitions dans Render. La checklist et les critères sont dans [`ZONE01_RENDER_GAMEPLAY_HANDOFF_v001.md`](ZONE01_RENDER_GAMEPLAY_HANDOFF_v001.md). Les cartes ne sont pas déclarées finales tant que cette passe n’a pas confirmé collisions, portées de saut, portes, ascenseurs et points d’arrivée.


A10 possède maintenant une planche dédiée v009 qui montre la référence intégrée, le parcours et l’assemblage Tiled v008. La transition chargement aller/retour vers Zone B est décrite dans `rooms/Zone01_salle10/gameplay/A10_ZONEB_GATE_HANDOFF_v001.json`; le côté Zone B et le lien au runtime restent à produire/tester.
