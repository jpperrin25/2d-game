# MAIN COORDINATE AND TRANSITION AUDIT

Generated: 2026-11-21T23:12:36.359503

## Coordinate System Analysis

### Tiled Coordinate System

- **origin**: top-left
- **y_direction**: DOWN
- **units**: pixels
- **evidence**: Tiled standard; MapCatalog.findAnchor returns point.getPoint().x, point.getPoint().y directly

### Libgdx Coordinate System

- **origin**: bottom-left
- **y_direction**: UP
- **units**: pixels
- **evidence**: GameScreen uses OrthographicCamera with Y up; WORLD_HEIGHT=320f

### Mapcatalog Findanchor

- **returns**: Tiled coordinates (Y down)
- **point_object**: returns point.x, point.y directly
- **rectangle_object**: returns rectangle.x + (width-playerWidth)/2, rectangle.y (bottom edge in Tiled)
- **facing_offset**: applies playerWidth offset based on facing direction
- **fallback**: uses object.getName() if no anchor_id match
- **evidence**: MapCatalog.java:79-95

### Collisionmanager

- **converts_y**: True
- **formula**: rectangle.y = mapHeightPx - rectangle.y - rectangle.height
- **evidence**: CollisionManager.java:42-44

### Gamescreen Loadmapatanchor

- **calls_findanchor**: True
- **passes_spawn_directly**: player.setMapPosition(spawn[0], spawn[1])
- **no_y_conversion**: True
- **evidence**: GameScreen.java:291-307

### Critical Finding

MapCatalog.findAnchor() returns TILED coordinates (Y down). GameScreen passes these directly to player.setMapPosition() which expects LIBGDX coordinates (Y up). This works only if anchor Y values in Tiled happen to match desired LibGDX Y positions. CollisionManager converts Y at load time. No conversion in MapCatalog.

### Support Y Px

- **used_in_main**: False
- **evidence**: Not referenced in MapCatalog, GameScreen, or CollisionManager

### Facing

- **used_in_main**: True
- **evidence**: MapCatalog.findAnchor applies facing offset (left/right/up/down) using playerWidth

### Transition Cooldown

- **value**: 0.35f seconds
- **purpose**: Prevents immediate re-trigger of transition after map change
- **evidence**: GameScreen.java:130, 310

## Transition Flow Analysis

### GameScreen.enterOverlappingTransition()

1. Iterates all map objects
2. Filters: name.startsWith("Exit") AND destination != null AND overlapsPlayer()
3. Checks requires: elevator_power, securityKeyA
4. Reads handoff property:
   - `room_map`: uses room_map property directly
   - `elevator_station_transfer`: resolves via MapCatalog.elevatorArrivalAnchor()
   - `corridor_map`: uses connector_id to find corridor map
5. Calls loadMapAtAnchor(destinationPath, arrivalAnchor)

### GameScreen.loadMapAtAnchor()

1. Loads new map via CompatibleTmxMapLoader
2. Calls MapCatalog.findAnchor(nextMap, anchorId, PLAYER_SIZE)
3. If anchor not found: ERROR, disposes new map, returns
4. Disposes old map and renderer
5. Sets new map, updates dimensions and layer groups
6. **player.setMapPosition(clamp(spawn[0], 0, mapWidth-PLAYER_SIZE), spawn[1])**
7. Sets transitionCooldown = 0.35f
8. Sets waitingForMovementRelease = true

## Bug de Retour Immédiat - Analysis

### Possible Causes

| Cause | Evidence | Verifiable Statically |
|-------|----------|----------------------|
| Arrival anchor inside Exit trigger zone of new room | Anchor position overlaps Exit rectangle in destination map | YES - check anchor (x,y) vs Exit rectangles |
| Return anchor inside Exit trigger zone of source room | return_spawn_anchor position overlaps Exit rectangle | YES - check return anchor vs Exit rectangles |
| transitionCooldown too short | 0.35s may be insufficient for player to move clear | REQUIRES FUNCTIONAL TEST |
| Player facing direction places them in trigger | MapCatalog.findAnchor applies facing offset | YES - check facing property |
| support_y_px not respected | Not used in MAIN code | YES - property exists but unused |
| Collision not loaded before position check | CollisionManager.setMap() called after player position | YES - order in loadMapAtAnchor() |

### Test Procedure for Each Connection

1. Launch game, reach source room
2. Approach Exit trigger
3. Verify transition triggers
4. Verify player appears at arrival_anchor in destination
5. Verify player does NOT immediately transition back
6. Verify player can move freely in destination
7. Approach return Exit
8. Verify return transition works
9. Verify player appears at return_spawn_anchor
10. Repeat 3x for reliability

## MAIN Code References

### MapCatalog

**File**: `core/src/main/java/com/metroidvania/world/MapCatalog.java`

- findAnchor_returns_tiled_coords: True
- findAnchor_handles_RectangleMapObject: True
- findAnchor_applies_facing: True
- findAnchor_fallback_to_name: True
- elevatorArrivalAnchor_reads_connector: True
- roomPath_uses_room_id: True
- connectorPath_uses_connector_id: True

### GameScreen

**File**: `core/src/main/java/com/metroidvania/screens/GameScreen.java`

- map_path_format: True
- exit_detection: True
- transition_cooldown: True
- cooldown_check: True
- handoff_room_map: True
- handoff_elevator: True
- handoff_corridor: True
- loadMapAtAnchor_calls_findAnchor: True
- player_setMapPosition: True
- requires_check: True

### CollisionManager

**File**: `core/src/main/java/com/metroidvania/physics/CollisionManager.java`

- layer_name: True
- y_conversion: True
- uses_RectangleMapObject: True
- no_OneWayPlatform: True

### CompatibleTmxMapLoader

**File**: `core/src/main/java/com/metroidvania/world/CompatibleTmxMapLoader.java`

- tsx_relative_resolution: True

