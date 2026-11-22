# FINAL INTEGRATION CHECKLIST — Ordered Operations

Generated: 2026-11-21T22:59:51.265181

## Pre-Integration (Audit Complete)

- [x] Git state verified for MAIN, BACKUP, TARGET
- [x] All 10 room TMX files inventoried
- [x] All elevator references identified
- [x] MAIN compatibility analyzed (6 classes)
- [x] Asset dependencies catalogued
- [x] Gameplay elements classified
- [x] Final connectivity matrix validated

## Phase 1: Prepare Working Copy

- [ ] Create working branch in TARGET: `feature/zone1-map-integration`
- [ ] Copy WORKTREE BACKUP assets/maps/Zone01_salle01-10/ to TARGET/assets/maps/
- [ ] Copy WORKTREE BACKUP assets/tilesets/production/Zone01/ to TARGET/assets/tilesets/production/
- [ ] Copy WORKTREE BACKUP assets/sprites/zone1/animations/objects/ to TARGET/assets/sprites/zone1/animations/
- [ ] Verify TARGET/assets/maps/Zone01_salle*/A*.tmx all present (10 files)
- [ ] Verify TARGET/assets/tilesets/... all TSX+PNG+JSON present
- [ ] Verify TARGET/assets/sprites/... all TSX+PNG+JSON present

## Phase 2: Remove Corridor Assets

- [ ] DELETE TARGET/assets/maps/Zone01_couloirs/C08_A08_A09/
- [ ] DELETE TARGET/assets/maps/Zone01_couloirs/C10_A08_A03/
- [ ] DELETE TARGET/assets/sprites/zone1/animations/elevators/
- [ ] DELETE TARGET/assets/sprites/zone1/animations/doors/airlock_locked/
- [ ] VERIFY no remaining references to C08/C10 in any TMX

## Phase 3: Clean Room TMX — Tileset References

- [ ] A02.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A03.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A04.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A05.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A06.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A07.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A08.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A09.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] A10.tmx: Remove `<tileset firstgid="21" source="../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx"/>`
- [ ] VERIFY firstgid sequencing remains valid (no gaps)

## Phase 4: Clean Room TMX — Elevator Exits

- [ ] A03.tmx: DELETE Exit_4_top object (elevator to A08 via C10)
- [ ] A07.tmx: MODIFY Exit_2_right — change `requires=elevator_power` → `requires=none`
- [ ] A08.tmx: DELETE Exit_2_top object (elevator to A09 via C08)
- [ ] A08.tmx: DELETE Exit_3_bottom object (elevator to A03 via C10)
- [ ] A09.tmx: DELETE Exit_1_bottom object (elevator to A08 via C08)
- [ ] VERIFY all remaining Exit_* objects have valid handoff=room_map

## Phase 5: Clean Room TMX — Elevator Gameplay Objects

- [ ] A03.tmx: DELETE Elevator_C10_A03_CallPanel, Elevator_C10_A03_Arrival, Elevator_C10_A03_Board, ElevatorPlatform_C10_A03, ElevatorPlatform_C10_A03_Collision
- [ ] A07.tmx: DELETE elevator_control, ElevatorNetworkControl, ElevatorNetworkConsole_A07
- [ ] A08.tmx: DELETE Elevator_A08_CallPanel, Elevator_A08_ArrivalAnchor, Elevator_A08_BoardAnchor, Elevator_C10_A08_CallPanel, Elevator_C10_A08_Arrival, Elevator_C10_A08_Board
- [ ] A09.tmx: DELETE Elevator_A09_CallPanel, Elevator_A09_ArrivalAnchor, Elevator_A09_BoardAnchor, ElevatorPlatform_A09, ElevatorPlatform_A09_Collision
- [ ] DECIDE: Keep or remove Platform_X_door_landing OneWayPlatform markers (visual only)

## Phase 6: Clean Room TMX — Orphaned Anchors

- [ ] A03.tmx: DELETE A03_C10_Arrival, A03_C10_Board SpawnAnchors
- [ ] A08.tmx: DELETE A08_ElevatorArrival, A08_ElevatorBoard, A08_C10_Arrival, A08_C10_Board SpawnAnchors
- [ ] A09.tmx: DELETE A09_ElevatorArrival, A09_ElevatorBoard SpawnAnchors
- [ ] VERIFY all return_spawn_anchor references point to existing anchors

## Phase 7: Add Missing Anchor ID

- [ ] A01.tmx: ADD property `anchor_id`=`A01_PlayerSpawn` to PlayerSpawn_A01 object

## Phase 8: Address A03↔A08 Connectivity Gap

- [ ] DECIDE: Add direct A03→A08 transition (recommended)
- [ ] If YES: A03.tmx ADD Exit_4_top (room_map to A08, arrival_anchor=A08_From_A03)
- [ ] If YES: A08.tmx ADD SpawnAnchor A08_From_A03 (x,y near A08 top connection)
- [ ] If YES: A08.tmx ADD Exit to A03 (room_map, arrival_anchor=A03_From_A08)
- [ ] If YES: A03.tmx ADD SpawnAnchor A03_From_A08 (x,y near A03 Exit_4_top)

## Phase 9: Verify Map Root Properties

- [ ] ALL maps: Verify `room_id` property exists and matches folder name (A01-A10)
- [ ] REMOVE `connector_id=C08_A08_A09` from A08, A09 map properties
- [ ] REMOVE `connector_id=C10_A08_A03` from A03, A08 map properties
- [ ] REMOVE all `boarding_anchor_at_*`, `arrival_anchor_at_*`, `boarding_anchor_in_room`, `arrival_anchor_in_room`

## Phase 10: Validate Collision Layers

- [ ] ALL maps: Verify layer named exactly `Collision` exists
- [ ] ALL maps: Verify `Collision` layer contains RectangleMapObjects
- [ ] TEST: CollisionManager.setMap() loads without error

## Phase 11: Build & Compile Verification

- [ ] `./gradlew compileJava` — SUCCESS
- [ ] `./gradlew lwjgl3:compileJava` — SUCCESS
- [ ] No missing resource errors in console

## Phase 12: Functional Validation (Requires Local Graphics)

- [ ] Launch `./gradlew lwjgl3:run`
- [ ] A01 loads, player spawns at PlayerSpawn_A01
- [ ] A01→A02 transition works, player at A02_From_A01
- [ ] A02→A01 return works, player at A01_From_A02
- [ ] A02→A03 works
- [ ] A03→A02, A03→A04, A03→A05 work
- [ ] A07→A08 works (no elevator_power required)
- [ ] A08→A07, A08→A09, A09→A10 work
- [ ] A10→A09 return works
- [ ] Collision works in all rooms
- [ ] Camera follows player correctly
- [ ] Transition cooldown prevents instant return

## Go/No-Go Criteria

**GO** if:
- All Phase 1-11 complete without errors
- Functional validation (Phase 12) passes for A01→A10 path
- No console errors loading maps or resources

**NO-GO** if:
- Any map fails to load (missing TSX/PNG)
- Any transition fails (missing anchor)
- Collision missing in any room
- A08 inaccessible from A03 without 4+ hops

---
*Checklist complete. Ready for integration upon authorization.*
