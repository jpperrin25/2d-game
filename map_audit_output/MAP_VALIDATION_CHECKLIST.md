# MAP VALIDATION CHECKLIST

Generated: 2026-11-21T22:40:21.922543

## Pre-Merge Validation

- [ ] WORKTREE BACKUP integrity verified
- [ ] All main TMX files identified (12 maps)
- [ ] All tilesets (TSX + JSON) identified
- [ ] All image dependencies resolved
- [ ] No missing dependencies
- [ ] Compatibility issues documented

## Per-Map Validation

### C08_A08_A09

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 0
- [ ] Doors/transitions: 0

### C10_A08_A03

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 0
- [ ] Doors/transitions: 0

### A01

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 2
  - [ ] Anchor `PlayerSpawn_A01` at (128.0, 260.0)
  - [ ] Anchor `A01_From_A02` at (672.0, 228.0)
- [ ] Doors/transitions: 2
  - [ ] Door `ExitToA02` -> A02 (handoff: None)
  - [ ] Door `Exit_A02_Trigger` -> A02 (handoff: room_map)

### A02

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 2
  - [ ] Anchor `A02_From_A01` at (32.0, 160.0)
  - [ ] Anchor `A02_From_A03` at (320.0, 112.0)
- [ ] Doors/transitions: 5
  - [ ] Door `Exit_1_left` -> A01 (handoff: room_map)
  - [ ] Door `DoorVisual_1_left` -> A01 (handoff: None)
  - [ ] Door `Exit_2_right` -> A03 (handoff: room_map)
  - [ ] Door `DoorVisual_2_right` -> A03 (handoff: None)
  - [ ] Door `Platform_5_door_landing` -> None (handoff: None)

### A03

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 5
  - [ ] Anchor `Elevator_C10_A03_Arrival` at (688.0, 80.0)
  - [ ] Anchor `Elevator_C10_A03_Board` at (720.0, 80.0)
  - [ ] Anchor `A03_From_A02` at (32.0, 448.0)
  - [ ] Anchor `A03_From_A04` at (128.0, 80.0)
  - [ ] Anchor `A03_From_A05` at (1216.0, 448.0)
- [ ] Doors/transitions: 11
  - [ ] Door `Exit_1_left` -> A02 (handoff: room_map)
  - [ ] Door `DoorVisual_1_left` -> A02 (handoff: None)
  - [ ] Door `Exit_2_right` -> A05 (handoff: room_map)
  - [ ] Door `DoorVisual_2_right` -> A05 (handoff: None)
  - [ ] Door `Exit_3_top` -> A04 (handoff: room_map)
  - [ ] Door `DoorVisual_3_top` -> A04 (handoff: None)
  - [ ] Door `Exit_4_top` -> A08 (handoff: elevator_station_transfer)
  - [ ] Door `DoorVisual_4_top` -> A08 (handoff: None)
  - [ ] Door `Platform_12_door_landing` -> None (handoff: None)
  - [ ] Door `Platform_13_door_landing` -> None (handoff: None)
  - [ ] Door `Platform_14_door_landing` -> None (handoff: None)

### A04

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 1
  - [ ] Anchor `A04_From_A03` at (224.0, 224.0)
- [ ] Doors/transitions: 5
  - [ ] Door `Exit_1_bottom` -> A03 (handoff: room_map)
  - [ ] Door `DoorVisual_1_bottom` -> A03 (handoff: None)
  - [ ] Door `Exit_2_top` -> ARCHIVE HAUTE (handoff: direct_room_handoff)
  - [ ] Door `DoorVisual_2_top` -> ARCHIVE HAUTE (handoff: None)
  - [ ] Door `Platform_7_door_landing` -> None (handoff: None)

### A05

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 2
  - [ ] Anchor `A05_From_A03` at (32.0, 256.0)
  - [ ] Anchor `A05_From_A06` at (960.0, 160.0)
- [ ] Doors/transitions: 5
  - [ ] Door `Exit_1_left` -> A03 (handoff: room_map)
  - [ ] Door `DoorVisual_1_left` -> A03 (handoff: None)
  - [ ] Door `Exit_2_right` -> A06 (handoff: room_map)
  - [ ] Door `DoorVisual_2_right` -> A06 (handoff: None)
  - [ ] Door `Platform_6_door_landing` -> None (handoff: None)

### A06

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 2
  - [ ] Anchor `A06_From_A05` at (32.0, 416.0)
  - [ ] Anchor `A06_From_A07` at (512.0, 432.0)
- [ ] Doors/transitions: 6
  - [ ] Door `Exit_1_left` -> A05 (handoff: room_map)
  - [ ] Door `DoorVisual_1_left` -> A05 (handoff: None)
  - [ ] Door `Exit_2_right` -> A07 (handoff: room_map)
  - [ ] Door `DoorVisual_2_right` -> A07 (handoff: None)
  - [ ] Door `Platform_7_door_landing` -> None (handoff: None)
  - [ ] Door `Platform_8_door_landing` -> None (handoff: None)

### A07

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 2
  - [ ] Anchor `A07_From_A06` at (32.0, 368.0)
  - [ ] Anchor `A07_From_A08` at (960.0, 368.0)
- [ ] Doors/transitions: 6
  - [ ] Door `Exit_1_left` -> A06 (handoff: room_map)
  - [ ] Door `DoorVisual_1_left` -> A06 (handoff: None)
  - [ ] Door `Exit_2_right` -> A08 (handoff: room_map)
  - [ ] Door `DoorVisual_2_right` -> A08 (handoff: None)
  - [ ] Door `Platform_11_door_landing` -> None (handoff: None)
  - [ ] Door `Platform_12_door_landing` -> None (handoff: None)

### A08

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 5
  - [ ] Anchor `Elevator_A08_ArrivalAnchor` at (368.0, 816.0)
  - [ ] Anchor `Elevator_A08_BoardAnchor` at (400.0, 816.0)
  - [ ] Anchor `Elevator_C10_A08_Arrival` at (80.0, 816.0)
  - [ ] Anchor `Elevator_C10_A08_Board` at (112.0, 816.0)
  - [ ] Anchor `A08_From_A07` at (32.0, 752.0)
- [ ] Doors/transitions: 7
  - [ ] Door `Exit_1_left` -> A07 (handoff: room_map)
  - [ ] Door `DoorVisual_1_left` -> A07 (handoff: None)
  - [ ] Door `Exit_2_top` -> A09 (handoff: elevator_station_transfer)
  - [ ] Door `DoorVisual_2_top` -> A09 (handoff: None)
  - [ ] Door `Exit_3_bottom` -> A03 (handoff: elevator_station_transfer)
  - [ ] Door `DoorVisual_3_bottom` -> A03 (handoff: None)
  - [ ] Door `Platform_11_door_landing` -> None (handoff: None)

### A09

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 3
  - [ ] Anchor `Elevator_A09_ArrivalAnchor` at (352.0, 304.0)
  - [ ] Anchor `Elevator_A09_BoardAnchor` at (384.0, 304.0)
  - [ ] Anchor `A09_From_A10` at (1216.0, 320.0)
- [ ] Doors/transitions: 4
  - [ ] Door `Exit_1_bottom` -> A08 (handoff: elevator_station_transfer)
  - [ ] Door `DoorVisual_1_bottom` -> A08 (handoff: None)
  - [ ] Door `Exit_2_right` -> A10 (handoff: room_map)
  - [ ] Door `DoorVisual_2_right` -> A10 (handoff: None)

### A10

- [ ] TMX file copied to target
- [ ] All tilesets available in target
- [ ] All image layers load correctly
- [ ] Collision layer '['Collision']' has objects
- [ ] Spawn anchors present: 2
  - [ ] Anchor `A10_ReturnSpawn_FromZoneB` at (672.0, 352.0)
  - [ ] Anchor `A10_From_A09` at (32.0, 384.0)
- [ ] Doors/transitions: 3
  - [ ] Door `Exit_1_left` -> A09 (handoff: room_map)
  - [ ] Door `DoorVisual_1_left` -> A09 (handoff: None)
  - [ ] Door `Exit_2_right` -> ZONE B (handoff: loading_room_transition)

## Post-Merge Functional Tests

- [ ] GameScreen loads A01 without error
- [ ] Player spawns at correct anchor in A01
- [ ] Collision detection works on FloorSolid
- [ ] Player can move horizontally without clipping
- [ ] Player jumps and lands correctly
- [ ] Transitions A01->A02 work
- [ ] Player spawns at correct anchor in A02
- [ ] All Zone 1 rooms load and connect
- [ ] Corridor transitions (C08, C10) work
- [ ] Enemy spawns work in each room
- [ ] Camera follows player correctly
