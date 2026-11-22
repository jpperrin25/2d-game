# FINAL MAP INTEGRATION AUDIT — ORPHEUS/NÉRÉIDE-7

Generated: 2026-11-21T22:59:51.263319

## Executive Summary

- **Decision**: Abandon elevators C08 (A08↔A09) and C10 (A03↔A08)
- **Target**: Direct room-to-room network A01-A10
- **Maps to integrate**: 10 rooms (A01-A10), 0 corridors
- **Blocking issues**: 3 critical (A07→A08 requires elevator_power, A03/A08/A09 elevator exits, missing A01 spawn anchor_id)
- **Corrections needed**: ~25 TMX modifications across 7 maps

## Git State Verification

| Repo | Path | Branch | HEAD | Status |
|------|------|--------|------|--------|
| MAIN (SYNC) | /home/cobras/pré-msc jean-philippe perrin/2D Game/MyFirstLibGDXGame_SYNC | feature/player | b4a7a48 | Modified assets/maps, core/src |
| WORKTREE BACKUP | /home/cobras/2DGame_develop_worktree_backup_20261121_165853 | develop-pre-main | cc024ca | Untracked assets/*, core/* |
| TARGET | /home/cobras/2DGame_develop_worktree | develop-pre-main | cc024ca | Deleted backup files, new core/* dirs |

## Compatibility with MAIN — Critical Findings

### 1. Quel chemin de map MAIN attend-il ?

**Answer**: Chemin relatif au dossier assets/ : 'maps/Zone01_salle01/A01.tmx' (ex: mapPath dans GameScreen ligne 63). MapCatalog.findMap() cherche dans Gdx.files.internal('maps') récursivement (ligne 55-68).

**Source**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:63` — `GameScreen constructor, MapCatalog.findMap()`

**Adaptation Required**: Copier les TMX sous assets/maps/ en préservant la structure Zone01_salle01/ etc.

### 2. Comment MAIN identifie-t-il une sortie de salle ?

**Answer**: GameScreen.enterOverlappingTransition() (ligne 243-281) cherche les objets dont le nom commence par 'Exit' (ligne 246: object.getName().startsWith('Exit')). Doit avoir property 'destination' non-null (ligne 247) et chevaucher le joueur.

**Source**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:243-281` — `enterOverlappingTransition()`

**Adaptation Required**: Tous les RoomTransition doivent avoir name='Exit_*' et property 'destination'.

### 3. Quelles propriétés TMX sont obligatoires ?

**Answer**: Pour handoff='room_map' : destination, handoff, room_map, arrival_anchor, return_spawn_anchor. Pour handoff='elevator_station_transfer' : destination, handoff, connector_id (ou connector_map), requires. Pour handoff='corridor_map' : connector_id (ou connector_map).

**Source**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:256-279` — `enterOverlappingTransition()`

**Adaptation Required**: Vérifier que chaque Exit a toutes les propriétés requises selon son handoff.

### 4. Comment MAIN retrouve-t-il une ancre d'arrivée ?

**Answer**: MapCatalog.findAnchor(map, anchorId, playerWidth) (ligne 72-99) : cherche dans tous les layers/objects un objet avec property 'anchor_id' OU name == anchorId. Supporte PointMapObject (retourne point.x, point.y) et RectangleMapObject (calcule bottom-center x, y). Applique facing offset.

**Source**: `core/src/main/java/com/metroidvania/world/MapCatalog.java:72-99` — `findAnchor()`

**Adaptation Required**: Chaque ancre doit avoir anchor_id OU name unique. RectangleMapObject preferred pour support_checked.

### 5. Un objet Spawn doit-il obligatoirement avoir anchor_id ?

**Answer**: NON - findAnchor() fait fallback sur object.getName() (ligne 78: !anchorId.equals(objectAnchor) && !anchorId.equals(object.getName())). MAIS anchor_id property est plus robuste et nécessaire pour SpawnAnchor class. PlayerSpawn_A01 dans A01 n'a que name='PlayerSpawn_A01'.

**Source**: `core/src/main/java/com/metroidvania/world/MapCatalog.java:77-78` — `findAnchor()`

**Adaptation Required**: AJOUTER anchor_id='A01_PlayerSpawn' à PlayerSpawn_A01 pour cohérence.

### 6. Quelle convention de coordonnées MAIN utilise-t-il pour les ancres ?

**Answer**: Tiled coordinates (top-left origin, Y down). MapCatalog.findAnchor() retourne x,y Tiled. GameScreen.loadMapAtAnchor() passe spawn[0], spawn[1] directement à player.setMapPosition() (ligne 307). CollisionManager convertit Y (ligne 43: mapHeightPx - y - height). Player utilise LibGDX coords (bottom-left, Y up). PAS de conversion d'ancre dans MapCatalog.

**Source**: `core/src/main/java/com/metroidvania/world/MapCatalog.java:79-95; GameScreen.java:307; CollisionManager.java:43` — `findAnchor(), loadMapAtAnchor(), CollisionManager.loadCollisions()`

**Adaptation Required**: Les ancres dans TMX sont en coords Tiled. PAS de conversion Y nécessaire dans les maps.

### 7. Comment le joueur est-il positionné après le chargement ?

**Answer**: GameScreen.loadMapAtAnchor() (ligne 283-312) : appelle MapCatalog.findAnchor(), puis player.setMapPosition(clamp(spawn[0], 0, mapWidth-PLAYER_SIZE), spawn[1]). transitionCooldown=0.35s empêche retour immédiat.

**Source**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:283-312` — `loadMapAtAnchor()`

**Adaptation Required**: Les ancres de retour (return_spawn_anchor) doivent positionner le joueur hors de la zone de transition.

### 8. Comment les collisions sont-elles lues dans les maps ?

**Answer**: CollisionManager (ligne 55) cherche layer nommé 'Collision' exactement. Charge tous RectangleMapObject de ce layer. Convertit Y: rectangle.y = mapHeightPx - rectangle.y - rectangle.height (ligne 43). Utilise Rectangle.overlaps() pour détection.

**Source**: `core/src/main/java/com/metroidvania/physics/CollisionManager.java:35-51` — `loadCollisions(), setMap()`

**Adaptation Required**: Chaque map DOIT avoir un layer 'Collision' avec RectangleMapObjects. Couche 'OneWayPlatform' non gérée par CollisionManager actuel.

### 9. Quelles couches ou quels noms d'objets sont attendus ?

**Answer**: Layer 'Collision' (obligatoire pour CollisionManager). Objets 'Exit_*' pour transitions. Objets avec anchor_id pour spawns. Property 'room_id' sur map root pour MapCatalog.roomPath(). Property 'connector_id' sur map root pour MapCatalog.connectorPath(). Layer 'Foreground*' pour rendu avant-plan.

**Source**: `core/src/main/java/com/metroidvania/physics/CollisionManager.java:55; GameScreen.java:214; MapCatalog.java:24-30` — `setMap(), isA01Map(), roomPath(), connectorPath()`

**Adaptation Required**: Vérifier layer 'Collision' existe. Vérifier property 'room_id' sur chaque TMX.

### 10. Comment éviter qu'une transition déclenche immédiatement le retour ?

**Answer**: transitionCooldown = 0.35f dans loadMapAtAnchor() (ligne 310). Dans render(), transitionCooldown décrémenté (ligne 130) et enterOverlappingTransition() seulement si == 0 (ligne 133). Aussi: return_spawn_anchor doit placer le joueur HORS de la zone Exit de la salle d'arrivée.

**Source**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:130,133,310` — `render(), loadMapAtAnchor()`

**Adaptation Required**: Positionner ancres de retour loin des zones Exit. transitionCooldown 0.35s filet de sécurité.

### 11. Quelles propriétés des anciennes connexions par couloir sont ignorées/lues/obligatoires ?

**Answer**: LUES: handoff (corridor_map, room_map, elevator_station_transfer), destination, connector_id/connector_map, arrival_anchor, room_map, return_spawn_anchor, requires. IGNORÉES: boarding_anchor, boarding_anchor_at_top/bottom, arrival_anchor_at_top/bottom, arrival_anchor_in_room, handoff='use_existing_elevator_transfer', connector_id sur couloirs C08/C10. OBLIGATOIRES pour room_map: room_map property.

**Source**: `core/src/main/java/com/metroidvania/screens/GameScreen.java:256-279; MapCatalog.java:102-124` — `enterOverlappingTransition(), elevatorArrivalAnchor()`

**Adaptation Required**: SUPPRIMER tous handoff='elevator_station_transfer' et 'corridor_map'. Garder uniquement 'room_map'.

### 12. Quelles adaptations sont nécessaires dans les TMX pour correspondre exactement à MAIN ?

**Answer**: 1. SUPPRIMER C08/C10 couloirs et leurs références. 2. Changer A07->A08 Exit_2_right: handoff='room_map', room_map='Zone01_salle08/A08.tmx', arrival_anchor='A08_From_A07', return_spawn_anchor='A07_From_A08', requires='none' (retirer elevator_power). 3. SUPPRIMER A03 Exit_4_top (elevator vers A08), A08 Exit_2_top (elevator vers A09), A08 Exit_3_bottom (elevator vers A03), A09 Exit_1_bottom (elevator vers A08). 4. SUPPRIMER tous objets ElevatorStation, ElevatorPlatform, ElevatorCallPanel, ancres Elevator*. 5. AJOUTER anchor_id à PlayerSpawn_A01. 6. AJOUTER transition directe A03<->A08 si nécessaire. 7. Vérifier layer 'Collision' sur toutes les maps.

**Source**: `Multiple` — `Multiple`

**Adaptation Required**: Voir MAP_CLEANUP_PLAN.md pour liste complète.

## Elevator References to Remove

### Corridor Maps (DELETE entirely)
- `assets/maps/Zone01_couloirs/C08_A08_A09/`
- `assets/maps/Zone01_couloirs/C10_A08_A03/`

### Room Exit Objects (DELETE)
**A03**:
  - Exit_4_top (elevator_station_transfer to A08 via C10)
  - Elevator_C10_A03_CallPanel
  - Elevator_C10_A03_Arrival
  - Elevator_C10_A03_Board
  - ElevatorPlatform_C10_A03
  - ElevatorPlatform_C10_A03_Collision
**A07**:
  - elevator_control
  - ElevatorNetworkControl
  - ElevatorNetworkConsole_A07
**A08**:
  - Exit_2_top (elevator_station_transfer to A09 via C08)
  - Exit_3_bottom (elevator_station_transfer to A03 via C10)
  - Elevator_A08_CallPanel
  - Elevator_A08_ArrivalAnchor
  - Elevator_A08_BoardAnchor
  - Elevator_C10_A08_CallPanel
  - Elevator_C10_A08_Arrival
  - Elevator_C10_A08_Board
**A09**:
  - Exit_1_bottom (elevator_station_transfer to A08 via C08)
  - Elevator_A09_CallPanel
  - Elevator_A09_ArrivalAnchor
  - Elevator_A09_BoardAnchor
  - ElevatorPlatform_A09
  - ElevatorPlatform_A09_Collision

### Room Properties (MODIFY)
**A03**:
  - connector_id=C10_A08_A03 (on Exit_4_top)
  - requires=elevator_power (on Exit_4_top)
**A07**:
  - requires=elevator_power (on Exit_2_right to A08)
**A08**:
  - connector_id=C08_A08_A09 (on Exit_2_top)
  - connector_id=C10_A08_A03 (on Exit_3_bottom)
  - requires=elevator_power (on Exit_2_top, Exit_3_bottom)
**A09**:
  - connector_id=C08_A08_A09 (on Exit_1_bottom)
  - requires=elevator_power (on Exit_1_bottom)

### Tileset References (REMOVE from TMX)
- `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx` (referenced by A02-A10)
- `assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx` (referenced by A02-A10)
- `assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx` (referenced by A02-A10)
- `assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx` (referenced by A02-A10)
- `assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx` (referenced by A02-A10)
- `assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx` (referenced by A02-A10)

### Sprite Animations (REMOVE from TMX)
- `assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` (referenced by A02-A10)
- `assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx` (referenced by A02-A10)
- `assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx` (referenced by A02-A10)
- `assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx` (referenced by A02-A10)
- `assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx` (referenced by A02-A10)

## Final Network After Cleanup

```
A01 ←→ A02 ←→ A03 ←→ A04
              ↓
              A05 ←→ A06 ←→ A07 ←→ A08 ←→ A09 ←→ A10 → ZONE B
```

**Missing direct connection**: A03→A08 (was via C10 elevator). Options:
1. Add direct A03 Exit → A08 (requires new Exit object + anchor in A08)
2. Route via A07→A08 (longer path)
3. Accept A08 only accessible from A07/A09

## Blocking Issues Summary

| Severity | Issue | Location | Resolution |
|----------|-------|----------|------------|
| CRITICAL | A07→A08 requires elevator_power | A07 Exit_2_right | Change requires='none' |
| CRITICAL | 4 elevator exits reference C08/C10 | A03, A08, A09 | Delete exits + anchors |
| CRITICAL | PlayerSpawn_A01 missing anchor_id | A01 | Add anchor_id='A01_PlayerSpawn' |
| HIGH | A03_C10_Arrival/Board anchors orphaned | A03 | Remove |
| HIGH | A08/A09 elevator anchors orphaned | A08, A09 | Remove |
| HIGH | Elevator TSX referenced by A02-A10 | All room TMX | Remove tileset refs |
| MEDIUM | A04 Exit_2_top destination 'ARCHIVE HAUTE' unresolved | A04 | Clarify or remove |
| MEDIUM | OneWayPlatform not handled by CollisionManager | All maps | Document limitation |
| LOW | A10 Exit_2_right to ZONE B (loading_room_transition) | A10 | Keep for future |

## Conclusion

**INTEGRATION POSSIBLE WITH ADAPTATIONS**.

No absolute blockers. All required changes are TMX-side (no Java modifications needed). The MAIN codebase already supports direct room_map transitions. Elevator system is cleanly separable — removing C08/C10 and their references leaves a coherent linear+hub network. Estimated effort: ~2 hours of TMX editing across 7 maps.
