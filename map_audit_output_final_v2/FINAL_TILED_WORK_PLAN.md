# FINAL TILED WORK PLAN

Generated: 2026-11-21T23:12:36.360824

**Ordre de travail manuel dans Tiled** — Ne pas automatiser.

## Phase 1: Supprimer les Références Ascenseur

1. **A01.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A01.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx` (firstgid=26)
1. **A02.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A02.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A03.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A03.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A04.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A04.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A05.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A05.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A06.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A06.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A07.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A07.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A08.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A08.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A09.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A09.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **A10.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=21)
1. **A10.tmx** → Tilesets → Supprimer: `../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=22)
1. **C08_A08_A09.tmx** → Tilesets → Supprimer: `../../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=17)
1. **C08_A08_A09.tmx** → Tilesets → Supprimer: `../../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=30)
1. **C10_A08_A03.tmx** → Tilesets → Supprimer: `../../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` (firstgid=17)
1. **C10_A08_A03.tmx** → Tilesets → Supprimer: `../../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (firstgid=30)

## Phase 2: Corriger les Sorties (RoomTransition)

2. **A03.tmx** → Objet `Exit_4_top` →
   - handoff: `elevator_station_transfer` → `room_map`
   - connector_id: `C10_A08_A03` → (supprimer)
   - requires: `elevator_power` → `none`
   - room_map: (vide) → `Zone01_salle08/A08.tmx`

2. **A08.tmx** → Objet `Exit_2_top` →
   - handoff: `elevator_station_transfer` → `room_map`
   - connector_id: `C08_A08_A09` → (supprimer)
   - requires: `elevator_power` → `none`
   - room_map: (vide) → `Zone01_salle09/A09.tmx`

2. **A08.tmx** → Objet `Exit_3_bottom` →
   - handoff: `elevator_station_transfer` → `room_map`
   - connector_id: `C10_A08_A03` → (supprimer)
   - requires: `elevator_power` → `none`
   - room_map: (vide) → `Zone01_salle03/A03.tmx`

2. **A09.tmx** → Objet `Exit_1_bottom` →
   - handoff: `elevator_station_transfer` → `room_map`
   - connector_id: `C08_A08_A09` → (supprimer)
   - requires: `elevator_power` → `none`
   - room_map: (vide) → `Zone01_salle08/A08.tmx`

## Phase 3: Corriger A07→A08 (Requiert elevator_power)

3. **A07.tmx** → Objet `Exit_2_right` → requires: `elevator_power` → `none`
   - arrival_anchor: `A08_From_A07` ✓ (existe)
   - return_spawn_anchor: `A07_From_A08` ✓ (existe)
   - handoff: `room_map` ✓
   - room_map: `Zone01_salle08/A08.tmx` ✓

## Phase 4: Créer Connexion Directe A08↔A09 (Remplace C08)

4a. **A08.tmx** → Nouvelle sortie (Rectangle) vers A09:
   - Nom: `Exit_A09_Direct`
   - Position: Zone de connexion géométrique vers A09 (bas de A08, vers y≈800)
   - Type: RoomTransition
   - destination: `A09`
   - handoff: `room_map`
   - room_map: `Zone01_salle09/A09.tmx`
   - arrival_anchor: `A09_From_A08` (À CRÉER dans A09)
   - return_spawn_anchor: `A08_From_A09` (À CRÉER dans A08)
   - requires: `none`

4b. **A09.tmx** → Nouvelle sortie (Rectangle) vers A08:
   - Nom: `Exit_A08_Direct`
   - Position: Zone de connexion géométrique vers A08 (haut de A09, vers y≈0)
   - Type: RoomTransition
   - destination: `A08`
   - handoff: `room_map`
   - room_map: `Zone01_salle08/A08.tmx`
   - arrival_anchor: `A08_From_A09` (À CRÉER dans A08)
   - return_spawn_anchor: `A09_From_A08` (À CRÉER dans A09)
   - requires: `none`

## Phase 5: Créer Ancres Manquantes

5a. **A08.tmx** → Objet SpawnAnchor `A08_From_A09`:
   - Position: Près de la zone de sortie vers A09 (x≈32, y≈750)
   - Dimensions: 32x32
   - anchor_id: `A08_From_A09`
   - facing: `left` (vers l'intérieur)
   - support_checked: true
   - support_y_px: 780 (vérifier sol)

5b. **A09.tmx** → Objet SpawnAnchor `A09_From_A08`:
   - Position: Près de la zone de sortie vers A08 (x≈1200, y≈50)
   - Dimensions: 32x32
   - anchor_id: `A09_From_A08`
   - facing: `right`
   - support_checked: true
   - support_y_px: 80 (vérifier sol)

## Phase 6: (Optionnel) Connexion Directe A03↔A08 (Remplace C10)

6a. **A03.tmx** → Nouvelle sortie vers A08 (si jugé nécessaire):
   - arrival_anchor: `A08_From_A03` (À CRÉER dans A08)
   - return_spawn_anchor: `A03_From_A08` (À CRÉER dans A03)
   - Note: Parcours via A05-A06-A07 existe déjà (3 sauts)

## Phase 7: Corriger PlayerSpawn_A01

7. **A01.tmx** → Objet `PlayerSpawn_A01`:
   - AJOUTER propriété: `anchor_id` = `A01_PlayerSpawn`
   - Raison: Cohérence avec MapCatalog.findAnchor()

## Phase 8: Neutraliser Objets Ascenseur

8. **A03.tmx** → Objet `Elevator_C10_A03_CallPanel` (ElevatorStation):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A03.tmx** → Objet `Elevator_C10_A03_Arrival` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A03.tmx** → Objet `Elevator_C10_A03_Board` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A03.tmx** → Objet `ElevatorPlatform_C10_A03` (ElevatorPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A03.tmx** → Objet `ElevatorPlatform_C10_A03_Collision` (OneWayMovingPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A07.tmx** → Objet `ElevatorNetworkControl` (Interaction):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A07.tmx** → Objet `ElevatorNetworkConsole_A07` (InteractiveTerminal):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `Elevator_A08_CallPanel` (ElevatorStation):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `Elevator_A08_ArrivalAnchor` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `Elevator_A08_BoardAnchor` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `Elevator_C10_A08_CallPanel` (ElevatorStation):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `Elevator_C10_A08_Arrival` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `Elevator_C10_A08_Board` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `ElevatorPlatform_A08` (ElevatorPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `ElevatorPlatform_C10_A08` (ElevatorPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `ElevatorPlatform_A08_Collision` (OneWayMovingPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A08.tmx** → Objet `ElevatorPlatform_C10_A08_Collision` (OneWayMovingPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A09.tmx** → Objet `Elevator_A09_CallPanel` (ElevatorStation):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A09.tmx** → Objet `Elevator_A09_ArrivalAnchor` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A09.tmx** → Objet `Elevator_A09_BoardAnchor` (SpawnAnchor):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A09.tmx** → Objet `ElevatorPlatform_A09` (ElevatorPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **A09.tmx** → Objet `ElevatorPlatform_A09_Collision` (OneWayMovingPlatform):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **C08_A08_A09.tmx** → Objet `ExistingElevatorTransferContract` (ElevatorTransferReference):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

8. **C10_A08_A03.tmx** → Objet `ExistingElevatorTransferContract` (ElevatorTransferReference):
   - visible: false
   - Supprimer propriétés: station_id, route, follows_object, etc.

## Phase 9: Supprimer Ancres Ascenseur Orphelines

9. **A03.tmx** → Supprimer ancre `Elevator_C10_A03_Arrival` (A03_C10_Arrival)
9. **A03.tmx** → Supprimer ancre `Elevator_C10_A03_Board` (A03_C10_Board)
9. **A08.tmx** → Supprimer ancre `Elevator_A08_ArrivalAnchor` (A08_ElevatorArrival)
9. **A08.tmx** → Supprimer ancre `Elevator_A08_BoardAnchor` (A08_ElevatorBoard)
9. **A08.tmx** → Supprimer ancre `Elevator_C10_A08_Arrival` (A08_C10_Arrival)
9. **A08.tmx** → Supprimer ancre `Elevator_C10_A08_Board` (A08_C10_Board)
9. **A09.tmx** → Supprimer ancre `Elevator_A09_ArrivalAnchor` (A09_ElevatorArrival)
9. **A09.tmx** → Supprimer ancre `Elevator_A09_BoardAnchor` (A09_ElevatorBoard)
## Phase 10: Traiter ARCHIVE HAUTE (A04)

10. **A04.tmx** → Objet `Exit_2_top`:
   - destination actuelle: `ARCHIVE HAUTE`
   - handoff: `direct_room_handoff`
   - DECISION REQUISE: Connecter à map existante, créer nouvelle map, ou neutraliser

## Phase 11: Vérifications Visuelles Tiled

11. Pour CHAQUE salle:
   - [ ] Layer 'Collision' existe et contient des RectangleMapObjects
   - [ ] Property 'room_id' à la racine = nom de la salle (A01-A10)
   - [ ] Toutes les sorties ont arrival_anchor valide
   - [ ] Toutes les ancres ont anchor_id unique
   - [ ] Aucune référence C08/C10/elevator_power restante
   - [ ] Firstgid des tilesets cohérents (pas de trous)

## Phase 12: Tests LibGDX (Après Intégration)

12. Lancer `./gradlew lwjgl3:run`:
   - [ ] A01 charge, joueur spawn à PlayerSpawn_A01
   - [ ] A01→A02→A01 aller-retour fonctionne
   - [ ] A02→A03→A02 aller-retour fonctionne
   - [ ] A03→A04, A03→A05 fonctionnent
   - [ ] A07→A08 fonctionne SANS elevator_power
   - [ ] A08↔A09 direct fonctionne
   - [ ] A09→A10→A09 fonctionne
   - [ ] Collisions fonctionnent dans toutes les salles
   - [ ] Pas de retour immédiat sur aucune transition
   - [ ] A10→Zone B gate accessible
