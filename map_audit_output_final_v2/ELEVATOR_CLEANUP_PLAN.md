# ELEVATOR CLEANUP PLAN

Generated: 2026-11-21T23:12:36.360323

## Elements to NEUTRALIZE (Keep in TMX but Disable)

| Map | Object | Type | Action |
|-----|--------|------|--------|
| A03 | Exit_4_top | RoomTransition | Change handoff to 'room_map', remove connector_id, set requires='none' |
| A03 | Elevator_C10_A03_CallPanel | ElevatorStation | Neutralize (set visible=false, remove properties) |
| A03 | Elevator_C10_A03_Arrival | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A03 | Elevator_C10_A03_Board | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A03 | ElevatorPlatform_C10_A03 | ElevatorPlatform | Neutralize (set visible=false, remove properties) |
| A03 | ElevatorPlatform_C10_A03_Collision | OneWayMovingPlatform | Neutralize (set visible=false, remove properties) |
| A07 | elevator_control | Interaction | Neutralize (set visible=false, remove properties) |
| A07 | ElevatorNetworkControl | Interaction | Neutralize (set visible=false, remove properties) |
| A07 | ElevatorNetworkConsole_A07 | InteractiveTerminal | Neutralize (set visible=false, remove properties) |
| A08 | Exit_2_top | RoomTransition | Change handoff to 'room_map', remove connector_id, set requires='none' |
| A08 | Exit_3_bottom | RoomTransition | Change handoff to 'room_map', remove connector_id, set requires='none' |
| A08 | Elevator_A08_CallPanel | ElevatorStation | Neutralize (set visible=false, remove properties) |
| A08 | Elevator_A08_ArrivalAnchor | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A08 | Elevator_A08_BoardAnchor | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A08 | Elevator_C10_A08_CallPanel | ElevatorStation | Neutralize (set visible=false, remove properties) |
| A08 | Elevator_C10_A08_Arrival | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A08 | Elevator_C10_A08_Board | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A08 | ElevatorPlatform_A08 | ElevatorPlatform | Neutralize (set visible=false, remove properties) |
| A08 | ElevatorPlatform_C10_A08 | ElevatorPlatform | Neutralize (set visible=false, remove properties) |
| A08 | ElevatorPlatform_A08_Collision | OneWayMovingPlatform | Neutralize (set visible=false, remove properties) |
| A08 | ElevatorPlatform_C10_A08_Collision | OneWayMovingPlatform | Neutralize (set visible=false, remove properties) |
| A09 | Exit_1_bottom | RoomTransition | Change handoff to 'room_map', remove connector_id, set requires='none' |
| A09 | Elevator_A09_CallPanel | ElevatorStation | Neutralize (set visible=false, remove properties) |
| A09 | Elevator_A09_ArrivalAnchor | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A09 | Elevator_A09_BoardAnchor | SpawnAnchor | Neutralize (set visible=false, remove properties) |
| A09 | ElevatorPlatform_A09 | ElevatorPlatform | Neutralize (set visible=false, remove properties) |
| A09 | ElevatorPlatform_A09_Collision | OneWayMovingPlatform | Neutralize (set visible=false, remove properties) |
| C08_A08_A09 | ExistingElevatorTransferContract | ElevatorTransferReference | Neutralize (set visible=false, remove properties) |
| C10_A08_A03 | ExistingElevatorTransferContract | ElevatorTransferReference | Neutralize (set visible=false, remove properties) |

## Elements to REMOVE (Delete from TMX)

| Map | Object | Reason |
|-----|--------|--------|
| A03 | Elevator_C10_A03_Arrival | Elevator-specific anchor |
| A03 | Elevator_C10_A03_Board | Elevator-specific anchor |
| A08 | Elevator_A08_ArrivalAnchor | Elevator-specific anchor |
| A08 | Elevator_A08_BoardAnchor | Elevator-specific anchor |
| A08 | Elevator_C10_A08_Arrival | Elevator-specific anchor |
| A08 | Elevator_C10_A08_Board | Elevator-specific anchor |
| A09 | Elevator_A09_ArrivalAnchor | Elevator-specific anchor |
| A09 | Elevator_A09_BoardAnchor | Elevator-specific anchor |

## Tileset References to REMOVE from Room TMX

| Map | TSX Reference | firstgid | Reason |
|-----|---------------|----------|--------|
| A01 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A01 | ../../sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx | 26 | Elevator-only tileset |
| A02 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A02 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A03 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A03 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A04 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A04 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A05 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A05 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A06 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A06 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A07 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A07 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A08 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A08 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A09 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A09 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| A10 | ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 21 | Elevator-only tileset |
| A10 | ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 22 | Elevator-only tileset |
| C08_A08_A09 | ../../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 17 | Elevator-only tileset |
| C08_A08_A09 | ../../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 30 | Elevator-only tileset |
| C10_A08_A03 | ../../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | 17 | Elevator-only tileset |
| C10_A08_A03 | ../../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | 30 | Elevator-only tileset |

## Assets to PRESERVE (Shared by Rooms)

| Asset | Type | Used By | Reason |
|-------|------|---------|--------|
| ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx | TSX | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../tilesets/production/Zone01/props/crate_standard_v001.tsx | TSX | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../tilesets/production/Zone01/props/generator_v001.tsx | TSX | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx | TSX | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx | TSX | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx | TSX | A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx | TSX | A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx | TSX | A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx | TSX | A02, A03, A04, A05, A06, A07, A08, A09, A10 | Shared by multiple rooms |
| ../../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx | TSX | C08_A08_A09, C10_A08_A03 | Shared by multiple rooms |
| ../../../tilesets/production/Zone01/props/pipe_modules_v001.tsx | TSX | C08_A08_A09, C10_A08_A03 | Shared by multiple rooms |
| ../../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx | TSX | C08_A08_A09, C10_A08_A03 | Shared by multiple rooms |
| ../../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx | TSX | C08_A08_A09, C10_A08_A03 | Shared by multiple rooms |
| ../../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx | TSX | C08_A08_A09, C10_A08_A03 | Shared by multiple rooms |

## Assets to REMOVE (Elevator-Specific Only)

| Asset | Type | Reason |
|-------|------|--------|
| ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | TSX | Exclusive to elevator system |
| ../../sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx | TSX | Exclusive to elevator system |
| ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | TSX | Exclusive to elevator system |
| ../../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx | TSX | Exclusive to elevator system |
| ../../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | TSX | Exclusive to elevator system |

## Platform_*_door_landing Markers

These OneWayPlatform objects appear to be visual markers for elevator landing positions.
**MAIN does not support OneWayPlatform collision.**
Recommendation: Keep as visual decoration (rendered by GameMapRenderer) or remove if confusing.
Do NOT add collision logic - MAIN CollisionManager only reads 'Collision' layer.
