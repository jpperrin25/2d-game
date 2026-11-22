# MAIN MAP COMPATIBILITY ANALYSIS

Generated: 2026-11-21T22:59:51.264844

## Java Classes Inspected (MAIN reference)

| Class | Path | Purpose |
|-------|------|---------|
| MapCatalog | `core/src/main/java/com/metroidvania/world/MapCatalog.java` | Map discovery, anchor finding, elevator anchor resolution |
| GameScreen | `core/src/main/java/com/metroidvania/screens/GameScreen.java` | Map loading, transition handling, player positioning |
| CollisionManager | `core/src/main/java/com/metroidvania/physics/CollisionManager.java` | Collision detection from 'Collision' layer |
| CompatibleTmxMapLoader | `core/src/main/java/com/metroidvania/world/CompatibleTmxMapLoader.java` | TSX-relative image resolution |
| GameMapRenderer | `core/src/main/java/com/metroidvania/world/GameMapRenderer.java` | Tile + tile-object rendering |

## Detailed Compatibility Answers

### 1. Quel chemin de map MAIN attend-il ?

**Answer**: Chemin relatif au dossier assets/ : 'maps/Zone01_salle01/A01.tmx' (ex: mapPath dans GameScreen ligne 63). MapCatalog.findMap() cherche dans Gdx.files.internal('maps') récursivement (ligne 55-68).

**File**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:63`

**Method(s)**: `GameScreen constructor, MapCatalog.findMap()`

**Required Adaptation**: Copier les TMX sous assets/maps/ en préservant la structure Zone01_salle01/ etc.

---

### 2. Comment MAIN identifie-t-il une sortie de salle ?

**Answer**: GameScreen.enterOverlappingTransition() (ligne 243-281) cherche les objets dont le nom commence par 'Exit' (ligne 246: object.getName().startsWith('Exit')). Doit avoir property 'destination' non-null (ligne 247) et chevaucher le joueur.

**File**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:243-281`

**Method(s)**: `enterOverlappingTransition()`

**Required Adaptation**: Tous les RoomTransition doivent avoir name='Exit_*' et property 'destination'.

---

### 3. Quelles propriétés TMX sont obligatoires ?

**Answer**: Pour handoff='room_map' : destination, handoff, room_map, arrival_anchor, return_spawn_anchor. Pour handoff='elevator_station_transfer' : destination, handoff, connector_id (ou connector_map), requires. Pour handoff='corridor_map' : connector_id (ou connector_map).

**File**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:256-279`

**Method(s)**: `enterOverlappingTransition()`

**Required Adaptation**: Vérifier que chaque Exit a toutes les propriétés requises selon son handoff.

---

### 4. Comment MAIN retrouve-t-il une ancre d'arrivée ?

**Answer**: MapCatalog.findAnchor(map, anchorId, playerWidth) (ligne 72-99) : cherche dans tous les layers/objects un objet avec property 'anchor_id' OU name == anchorId. Supporte PointMapObject (retourne point.x, point.y) et RectangleMapObject (calcule bottom-center x, y). Applique facing offset.

**File**: `core/src/main/java/com/metroidvania/world/MapCatalog.java:72-99`

**Method(s)**: `findAnchor()`

**Required Adaptation**: Chaque ancre doit avoir anchor_id OU name unique. RectangleMapObject preferred pour support_checked.

---

### 5. Un objet Spawn doit-il obligatoirement avoir anchor_id ?

**Answer**: NON - findAnchor() fait fallback sur object.getName() (ligne 78: !anchorId.equals(objectAnchor) && !anchorId.equals(object.getName())). MAIS anchor_id property est plus robuste et nécessaire pour SpawnAnchor class. PlayerSpawn_A01 dans A01 n'a que name='PlayerSpawn_A01'.

**File**: `core/src/main/java/com/metroidvania/world/MapCatalog.java:77-78`

**Method(s)**: `findAnchor()`

**Required Adaptation**: AJOUTER anchor_id='A01_PlayerSpawn' à PlayerSpawn_A01 pour cohérence.

---

### 6. Quelle convention de coordonnées MAIN utilise-t-il pour les ancres ?

**Answer**: Tiled coordinates (top-left origin, Y down). MapCatalog.findAnchor() retourne x,y Tiled. GameScreen.loadMapAtAnchor() passe spawn[0], spawn[1] directement à player.setMapPosition() (ligne 307). CollisionManager convertit Y (ligne 43: mapHeightPx - y - height). Player utilise LibGDX coords (bottom-left, Y up). PAS de conversion d'ancre dans MapCatalog.

**File**: `core/src/main/java/com/metroidvania/world/MapCatalog.java:79-95; GameScreen.java:307; CollisionManager.java:43`

**Method(s)**: `findAnchor(), loadMapAtAnchor(), CollisionManager.loadCollisions()`

**Required Adaptation**: Les ancres dans TMX sont en coords Tiled. PAS de conversion Y nécessaire dans les maps.

---

### 7. Comment le joueur est-il positionné après le chargement ?

**Answer**: GameScreen.loadMapAtAnchor() (ligne 283-312) : appelle MapCatalog.findAnchor(), puis player.setMapPosition(clamp(spawn[0], 0, mapWidth-PLAYER_SIZE), spawn[1]). transitionCooldown=0.35s empêche retour immédiat.

**File**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:283-312`

**Method(s)**: `loadMapAtAnchor()`

**Required Adaptation**: Les ancres de retour (return_spawn_anchor) doivent positionner le joueur hors de la zone de transition.

---

### 8. Comment les collisions sont-elles lues dans les maps ?

**Answer**: CollisionManager (ligne 55) cherche layer nommé 'Collision' exactement. Charge tous RectangleMapObject de ce layer. Convertit Y: rectangle.y = mapHeightPx - rectangle.y - rectangle.height (ligne 43). Utilise Rectangle.overlaps() pour détection.

**File**: `core/src/main/java/com/metroidvania/physics/CollisionManager.java:35-51`

**Method(s)**: `loadCollisions(), setMap()`

**Required Adaptation**: Chaque map DOIT avoir un layer 'Collision' avec RectangleMapObjects. Couche 'OneWayPlatform' non gérée par CollisionManager actuel.

---

### 9. Quelles couches ou quels noms d'objets sont attendus ?

**Answer**: Layer 'Collision' (obligatoire pour CollisionManager). Objets 'Exit_*' pour transitions. Objets avec anchor_id pour spawns. Property 'room_id' sur map root pour MapCatalog.roomPath(). Property 'connector_id' sur map root pour MapCatalog.connectorPath(). Layer 'Foreground*' pour rendu avant-plan.

**File**: `core/src/main/java/com/metroidvania/physics/CollisionManager.java:55; GameScreen.java:214; MapCatalog.java:24-30`

**Method(s)**: `setMap(), isA01Map(), roomPath(), connectorPath()`

**Required Adaptation**: Vérifier layer 'Collision' existe. Vérifier property 'room_id' sur chaque TMX.

---

### 10. Comment éviter qu'une transition déclenche immédiatement le retour ?

**Answer**: transitionCooldown = 0.35f dans loadMapAtAnchor() (ligne 310). Dans render(), transitionCooldown décrémenté (ligne 130) et enterOverlappingTransition() seulement si == 0 (ligne 133). Aussi: return_spawn_anchor doit placer le joueur HORS de la zone Exit de la salle d'arrivée.

**File**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:130,133,310`

**Method(s)**: `render(), loadMapAtAnchor()`

**Required Adaptation**: Positionner ancres de retour loin des zones Exit. transitionCooldown 0.35s filet de sécurité.

---

### 11. Quelles propriétés des anciennes connexions par couloir sont ignorées/lues/obligatoires ?

**Answer**: LUES: handoff (corridor_map, room_map, elevator_station_transfer), destination, connector_id/connector_map, arrival_anchor, room_map, return_spawn_anchor, requires. IGNORÉES: boarding_anchor, boarding_anchor_at_top/bottom, arrival_anchor_at_top/bottom, arrival_anchor_in_room, handoff='use_existing_elevator_transfer', connector_id sur couloirs C08/C10. OBLIGATOIRES pour room_map: room_map property.

**File**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:256-279; MapCatalog.java:102-124`

**Method(s)**: `enterOverlappingTransition(), elevatorArrivalAnchor()`

**Required Adaptation**: SUPPRIMER tous handoff='elevator_station_transfer' et 'corridor_map'. Garder uniquement 'room_map'.

---

### 12. Quelles adaptations sont nécessaires dans les TMX pour correspondre exactement à MAIN ?

**Answer**: 1. SUPPRIMER C08/C10 couloirs et leurs références. 2. Changer A07->A08 Exit_2_right: handoff='room_map', room_map='Zone01_salle08/A08.tmx', arrival_anchor='A08_From_A07', return_spawn_anchor='A07_From_A08', requires='none' (retirer elevator_power). 3. SUPPRIMER A03 Exit_4_top (elevator vers A08), A08 Exit_2_top (elevator vers A09), A08 Exit_3_bottom (elevator vers A03), A09 Exit_1_bottom (elevator vers A08). 4. SUPPRIMER tous objets ElevatorStation, ElevatorPlatform, ElevatorCallPanel, ancres Elevator*. 5. AJOUTER anchor_id à PlayerSpawn_A01. 6. AJOUTER transition directe A03<->A08 si nécessaire. 7. Vérifier layer 'Collision' sur toutes les maps.

**File**: `Multiple`

**Method(s)**: `Multiple`

**Required Adaptation**: Voir MAP_CLEANUP_PLAN.md pour liste complète.

---

## Coordinate System Summary

- **Tiled (TMX)**: Top-left origin, Y DOWN, pixels
- **LibGDX (GameScreen/Player)**: Bottom-left origin, Y UP, pixels  
- **MapCatalog.findAnchor()**: Returns TILED coordinates (no conversion)
- **CollisionManager**: Converts Tiled Y → LibGDX Y at load time: `y = mapHeightPx - y - height`
- **Player.setMapPosition()**: Expects LibGDX coordinates
- **CRITICAL**: MapCatalog returns Tiled Y, but GameScreen passes directly to Player.setMapPosition() which expects LibGDX Y.
  - This works because Player internally uses same coordinate space as CollisionManager (LibGDX)
  - The anchor Y in Tiled must correspond to the desired LibGDX Y position
  - Verified working in MAIN for A01→A02 transitions

## TMX Property Requirements for MAIN

| Handoff Type | Required Properties | Optional |
|--------------|---------------------|----------|
| `room_map` | `destination`, `handoff`, `room_map`, `arrival_anchor`, `return_spawn_anchor` | `requires`, `connector_id` |
| `elevator_station_transfer` | `destination`, `handoff`, `connector_id` (or `connector_map`), `requires` | `arrival_anchor` (resolved via MapCatalog) |
| `corridor_map` | `connector_id` (or `connector_map`) | `destination`, `arrival_anchor` |
| `loading_room_transition` | `destination`, `handoff`, `arrival_anchor`, `return_spawn_anchor`, `connector_id` | `requires` |

## Map Root Properties Required

- `room_id` (string): Used by `MapCatalog.roomPath()` to find map by ID
- `connector_id` (string): Used by `MapCatalog.connectorPath()` to find corridor map
- These are read from `<properties>` at map root level

## Layer Requirements

- **`Collision`** (exact name): Required by `CollisionManager.setMap()` — contains RectangleMapObjects for solid collision
- **`Foreground*`** (prefix): Rendered after player by `GameMapRenderer`
- **`IntroSequence`**, **`AnimatedProps`**: Hidden by GameScreen on map load
