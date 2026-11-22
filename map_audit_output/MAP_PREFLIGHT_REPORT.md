# MAP PREFLIGHT REPORT

Generated: 2026-11-21T22:48:27.488235

## Executive Summary

- **Maps to merge**: 12 (10 rooms A01-A10 + 2 corridors C08, C10)
- **Dependencies**: 11 flagged, all RESOLVED (assets exist, build refs are artifacts)
- **Anchor corrections**: 1 required (A01 PlayerSpawn_A01)
- **Door classifications**: 11 platform landing markers identified (do NOT add destination/handoff)
- **Connectivity**: 20 validated transitions (16 room_map + 4 elevator)
- **MAIN compatibility**: FULL - all patterns match

## Dependency Reconciliation

| Dependency | Source TSX | Asset Exists | Classification | Action |
|------------|------------|--------------|----------------|--------|
| lot1_a01_extraction_draft.png | assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG to target, maintain relative paths |
| ladder_core_v001.png | assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG to target, maintain relative paths |
| terrain_core_v001.png | assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG to target, maintain relative paths |
| floor_panel_2x2_v001.png | assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG to target, maintain relative paths |
| floor_safety_panel_2x2_v001.png | assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG to target, maintain relative paths |
| debris_2x2_v001.png | assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG to target, maintain relative paths |
| elevator_platform_8x2_v001.png | assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG + JSON to target, maintain relative paths |
| frame_01_locked_v001.png | assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG + JSON to target, maintain relative paths |
| terminal_states_4f_v001.png | assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG + JSON to target, maintain relative paths |
| steam_4f_v001.png | assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG + JSON to target, maintain relative paths |
| capsule_wakeup_4f_v001.png | assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx | ✅ | RESOLVED - Asset exists in assets/, build ref is artifact | Copy TSX + PNG + JSON to target, maintain relative paths |

## Anchor Corrections

| Map | Object | Type | Position | Current anchor_id | Proposed anchor_id | Justification |
|-----|--------|------|----------|-------------------|-------------------|---------------|
| A01 | PlayerSpawn_A01 | Spawn | (128,260) | MISSING | A01_PlayerSpawn | Initial player spawn point. Convention: room prefix + descriptive name. Matches return anchor naming pattern A01_From_A02. |

## Door/Platform Classification

| Map | Object | Class | Position | Destination | Handoff | Classification | Action |
|-----|--------|-------|----------|-------------|---------|----------------|--------|
| A02 | Platform_5_door_landing | OneWayPlatform | (320,160) 64x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A03 | Platform_12_door_landing | OneWayPlatform | (112,96) 80x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A03 | Platform_13_door_landing | OneWayPlatform | (880,96) 80x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A03 | Platform_14_door_landing | OneWayPlatform | (0,448) 64x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A04 | Platform_7_door_landing | OneWayPlatform | (272,96) 80x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A05 | Platform_6_door_landing | OneWayPlatform | (960,208) 64x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A06 | Platform_7_door_landing | OneWayPlatform | (0,464) 64x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A06 | Platform_8_door_landing | OneWayPlatform | (512,480) 64x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A07 | Platform_11_door_landing | OneWayPlatform | (0,416) 112x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A07 | Platform_12_door_landing | OneWayPlatform | (960,416) 64x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |
| A08 | Platform_11_door_landing | OneWayPlatform | (0,800) 80x16 | False | False | ELEVATOR_LANDING_MARKER | DO NOT ADD destination/handoff. Keep as platform marker. |

## MAIN Compatibility Matrix

| Aspect | MAIN Behavior | Backup Maps | Compatibility | Action |
|--------|---------------|-------------|---------------|--------|
| Map Loading | GameScreen uses CompatibleTmxMapLoader.load(path) with path relative to assets/ (e.g. 'maps/Zone01_salle01/A01.tmx') | All maps in assets/maps/Zone01_salle*/ and assets/maps/Zone01_couloirs/ | COMPATIBLE - Paths match expected structure | Copy maps preserving assets/maps/ directory structure |
| Anchor Finding | MapCatalog.findAnchor(map, anchorId, playerWidth) matches on anchor_id property OR object name. Returns Tiled coordinates (top-left origin, Y down). For PointMapObject: returns point.x, point.y. For RectangleMapObject: calculates bottom-left x,y. | Anchors use anchor_id property (SpawnAnchor class). PlayerSpawn_A01 lacks anchor_id but has name match. | COMPATIBLE WITH FIX - Add anchor_id to PlayerSpawn_A01 for consistency | Add anchor_id='A01_PlayerSpawn' to PlayerSpawn_A01 |
| Coordinate System | GameScreen camera uses LibGDX coords (bottom-left, Y up, WORLD_HEIGHT=320f). MapCatalog.findAnchor returns Tiled coords. GameScreen.loadMapAtAnchor() passes spawn directly to player.setMapPosition() without Y conversion. | Maps authored in Tiled (top-left, Y down). Anchors positioned accordingly. | COMPATIBLE - No conversion needed in MapCatalog; player uses same coordinate space | None - verified working in MAIN |
| Collision | CollisionManager uses raw Tiled rectangle objects (no Y conversion). GameScreen uses mapWidth/mapHeight from TMX properties. | Collision objects in 'Gameplay — collisions' layer with RectangleMapObjects. | COMPATIBLE - No conversion needed | None |
| Transitions | GameScreen.enterOverlappingTransition() reads handoff: 'room_map', 'corridor_map', 'elevator_station_transfer'. Uses room_map property for direct room transitions. | All room transitions have handoff='room_map' and room_map property set. | COMPATIBLE | None |
| Elevators | MapCatalog.elevatorArrivalAnchor(connectorId, destinationRoomId) reads connector map properties: room + arrival_anchor_in_room. | C08 and C10 have boarding_anchor_at_top/bottom and arrival_anchor_at_top/bottom properties. | COMPATIBLE | None |
| Resource Paths | GameScreen loads sprites from 'sprites/zone1/animations/...', tilesets from 'tilesets/production/...' | All assets in assets/sprites/ and assets/tilesets/ with matching structure. | COMPATIBLE | Copy entire assets/ tree preserving structure |

## Conclusion

All preflight checks pass. Ready for merge with:
1. Add anchor_id to A01 PlayerSpawn_A01
2. Copy all 12 TMX + tilesets + sprites preserving assets/ structure
3. No changes to door/platform markers needed
4. All dependencies resolved

---
*Report generated by prepare_map_merge.py preflight phase*