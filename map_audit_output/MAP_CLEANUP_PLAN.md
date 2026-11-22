# MAP CLEANUP PLAN — Post-Elevator Removal

Generated: 2026-11-21T22:59:51.265043

## Phase 1: Delete Corridor Maps & Assets

| Action | Path | Reason |
|--------|------|--------|
| DELETE | `assets/maps/Zone01_couloirs/C08_A08_A09/` | Elevator C08 abandoned |
| DELETE | `assets/maps/Zone01_couloirs/C10_A08_A03/` | Elevator C10 abandoned |
| DELETE | `assets/sprites/zone1/animations/elevators/` | Elevator platform sprites |
| DELETE | `assets/sprites/zone1/animations/doors/airlock_locked/` | Airlock door (elevator) |
| DELETE | `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx` | Only used by C08/C10? Verify |

## Phase 2: Remove Tileset References from Room TMX

Each room A02-A10 references `elevator_platform_8x2_v001.tsx` (firstgid=21). Remove this `<tileset>` entry.

| Map | Tileset to Remove | firstgid |
|-----|-------------------|----------|
| A02 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A03 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A04 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A05 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A06 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A07 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A08 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A09 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |
| A10 | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |

## Phase 3: Remove Elevator Exit Objects

| Map | Exit Object | Type | Action |
|-----|-------------|------|--------|
| A03 | Exit_4_top | RoomTransition (elevator_station_transfer to A08 via C10) | DELETE |
| A07 | Exit_2_right | RoomTransition (room_map to A08, requires=elevator_power) | MODIFY: change requires='none', keep as direct |
| A08 | Exit_2_top | RoomTransition (elevator_station_transfer to A09 via C08) | DELETE |
| A08 | Exit_3_bottom | RoomTransition (elevator_station_transfer to A03 via C10) | DELETE |
| A09 | Exit_1_bottom | RoomTransition (elevator_station_transfer to A08 via C08) | DELETE |

## Phase 4: Remove Elevator Gameplay Objects

| Map | Objects to Delete |
|-----|-------------------|
| A03 | Elevator_C10_A03_CallPanel, Elevator_C10_A03_Arrival, Elevator_C10_A03_Board, ElevatorPlatform_C10_A03, ElevatorPlatform_C10_A03_Collision |
| A07 | elevator_control, ElevatorNetworkControl, ElevatorNetworkConsole_A07 |
| A08 | Elevator_A08_CallPanel, Elevator_A08_ArrivalAnchor, Elevator_A08_BoardAnchor, Elevator_C10_A08_CallPanel, Elevator_C10_A08_Arrival, Elevator_C10_A08_Board |
| A09 | Elevator_A09_CallPanel, Elevator_A09_ArrivalAnchor, Elevator_A09_BoardAnchor, ElevatorPlatform_A09, ElevatorPlatform_A09_Collision |

## Phase 5: Remove Orphaned Elevator Anchors

| Map | Anchors to Delete |
|-----|-------------------|
| A03 | A03_C10_Arrival, A03_C10_Board |
| A08 | A08_ElevatorArrival, A08_ElevatorBoard, A08_C10_Arrival, A08_C10_Board |
| A09 | A09_ElevatorArrival, A09_ElevatorBoard |

## Phase 6: Fix A07→A08 Direct Transition

**Current**: Exit_2_right has `handoff=room_map`, `room_map=Zone01_salle08/A08.tmx`, `arrival_anchor=A08_From_A07`, `return_spawn_anchor=A07_From_A08`, `requires=elevator_power`

**Required**: Change `requires=none` (remove elevator_power dependency). Anchors already exist and are valid.

## Phase 7: Add Missing A01 Spawn Anchor ID

**Object**: PlayerSpawn_A01 (id=6, type=Spawn, x=128, y=260)
**Add Property**: `anchor_id` = `A01_PlayerSpawn`
**Reason**: Consistency with MapCatalog.findAnchor() — works by name but anchor_id is robust.

## Phase 8: Verify Collision Layers

Ensure every map has a layer named exactly `Collision` containing RectangleMapObjects.
CollisionManager.setMap() looks for this exact name (line 55).

## Phase 9: Handle A03↔A08 Connectivity Gap

**Problem**: After removing C10 elevator, A03 loses direct connection to A08.
**Options**:
1. **Add A03 Exit → A08** (recommended): Create new Exit_4_top (or reuse slot) in A03 with handoff=room_map to A08, arrival_anchor=A08_From_A03 (NEW anchor needed in A08), return_spawn_anchor=A03_From_A08 (NEW anchor needed in A03).
2. **Route via A07**: A03→A05→A06→A07→A08 (4 hops) — long but functional.
3. **Add A08→A03 direct**: Only one direction needed if A03→A08 not critical.

## Phase 10: Clean Up Global Map Properties

Remove from map root `<properties>`:
- `connector_id=C08_A08_A09` (A08, A09)
- `connector_id=C10_A08_A03` (A03, A08)
- Any `boarding_anchor_at_top`, `arrival_anchor_at_top`, etc.

## Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| A08 becomes inaccessible from A03 | HIGH | Blocks vertical progression | Add direct A03↔A08 transition |
| Firstgid collision after removing elevator tileset | MEDIUM | Wrong tiles rendered | Verify firstgid assignments in each TMX |
| OneWayPlatform objects remain but non-functional | HIGH | Visual confusion | Document or remove Platform_X_door_landing markers |
| A04 Exit_2_top 'ARCHIVE HAUTE' unresolved | MEDIUM | Dead exit | Clarify design intent |
| Transition cooldown too short for new direct A07→A08 | LOW | Instant re-trigger | 0.35s cooldown should suffice |
