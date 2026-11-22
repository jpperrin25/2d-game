# MAP AUDIT REPORT

Generated: 2026-11-21T22:40:21.922543

## Summary

- Maps audited: 12
- Dependencies: 66
- Missing dependencies: 11
- Compatibility issues: 14

## Git Repository Status

### MAIN
- Path: /home/cobras/2DGame_develop_worktree
- Type: worktree
- HEAD: cc024ca510c75e1627bf5c776df1005815b9fd4c
- Branch: develop-pre-main
- Status: D MERGE_WORKPLAN_DEVELOP_PRE_MAIN.md
 D assets/_backups/20261106_113028/core/src/main/java/com/metroidvania/characters/Player.java
 D assets/_backups/20261106_113028/core/src/main/java/com/metroidvani

### WORKTREE_BACKUP
- Path: /home/cobras/2DGame_develop_worktree_backup_20261121_165853
- Type: worktree
- HEAD: cc024ca510c75e1627bf5c776df1005815b9fd4c
- Branch: develop-pre-main
- Status: D core/src/main/java/com/metroidvania/screens/BlankScreen.java
?? AUDIT_LOT_02_PLAYER.txt
?? MERGE_WORKPLAN_DEVELOP_PRE_MAIN_LOT02_UPDATED.md
?? MERGE_WORKPLAN_DEVELOP_PRE_MAIN_LOT03_AND_FINAL_CLEANUP

### TARGET
- Path: /home/cobras/2DGame_develop_worktree
- Type: worktree
- HEAD: cc024ca510c75e1627bf5c776df1005815b9fd4c
- Branch: develop-pre-main
- Status: D MERGE_WORKPLAN_DEVELOP_PRE_MAIN.md
 D assets/_backups/20261106_113028/core/src/main/java/com/metroidvania/characters/Player.java
 D assets/_backups/20261106_113028/core/src/main/java/com/metroidvani

### SYNC
- Path: /home/cobras/pré-msc jean-philippe perrin/2D Game/MyFirstLibGDXGame_SYNC
- Type: repo
- HEAD: b4a7a48d086d5329f84b268e4113af039d6ba8a9
- Branch: feature/player
- Status: D assets/character-pipeline/backups/enemies/glasswing_drifter/attack/20261106T101650Z/assets/character-pipeline/contact-sheets/enemies/glasswing_drifter/glasswing_drifter_attack_contact.png
 D assets/

## Maps Inventory

| Map | Dimensions | Tile Size | Layers | Tilesets | Collision Objects | Anchors | Doors | Enemies |
|-----|------------|-----------|--------|----------|-------------------|---------|-------|---------|
| C08_A08_A09 | 8x18 | 16x16 | 6 | 7 | 4 | 0 | 0 | 0 |
| C10_A08_A03 | 8x14 | 16x16 | 6 | 7 | 4 | 0 | 0 | 0 |
| A01 | 48x20 | 16x16 | 8 | 10 | 3 | 2 | 2 | 0 |
| A02 | 24x14 | 16x16 | 8 | 11 | 3 | 2 | 5 | 0 |
| A03 | 80x32 | 16x16 | 8 | 11 | 1 | 5 | 11 | 0 |
| A04 | 28x18 | 16x16 | 8 | 11 | 2 | 1 | 5 | 0 |
| A05 | 64x20 | 16x16 | 8 | 11 | 3 | 2 | 5 | 1 |
| A06 | 36x36 | 16x16 | 8 | 11 | 3 | 2 | 6 | 0 |
| A07 | 64x32 | 16x16 | 8 | 11 | 1 | 2 | 6 | 0 |
| A08 | 32x56 | 16x16 | 8 | 11 | 2 | 5 | 7 | 0 |
| A09 | 80x24 | 16x16 | 8 | 11 | 5 | 3 | 4 | 1 |
| A10 | 48x28 | 16x16 | 8 | 12 | 3 | 2 | 3 | 0 |

## Detailed Map Analysis

### C08_A08_A09

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_couloirs/C08_A08_A09/C08_A08_A09.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_couloirs/C08_A08_A09/C08_A08_A09.tmx`
- **Map Size**: 8 x 18 tiles (128 x 288 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - connector_id: C08_A08_A09
  - from_room: A08
  - to_room: A09
  - transition_kind: freight_elevator_shaft
  - screen_effect: short_black
  - design_status: corridor_visual_blockout_v003
  - corridor_theme: puits de fret — rails de guidage, plateforme et quais cargo
  - gameplay_width_tiles: 8
  - gameplay_height_tiles: 18
  - elevator_call_interaction: existing normal/ice armor terminal interaction
- **Tilesets** (7):
  - GID 1: ../../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 21: ../../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 24: ../../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 28: ../../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
  - GID 29: ../../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 30: ../../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
- **Layers** (6):
  - [tilelayer] Ground — running surface (visible=True, opacity=1.0)
  - [tilelayer] Structures — corridor shell (visible=True, opacity=1.0)
  - [tilelayer] Details — corridor accents (visible=True, opacity=1.0)
  - [objectgroup] Visuals — props (visible=True, opacity=1.0) - 1 objects
  - [objectgroup] Gameplay — transitions and anchors (visible=True, opacity=1.0) - 2 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 4 objects
- **Collision Objects** (4):
  - Shaft_Side_Left () at (0.0, 0.0) 16.0x288.0
  - Shaft_Side_Right () at (112.0, 0.0) 16.0x288.0
  - Landing_Top () at (16.0, 48.0) 96.0x16.0
  - Landing_Bottom () at (16.0, 240.0) 96.0x16.0
- **Spawn Anchors** (0):
- **Doors/Transitions** (0):
- **Enemies** (0):
- **Image Layers** (1):
  - Background — corridor architecture v002: ../../../visuals/production/Zone01/corridors/C08_A08_A09/Lot02_Parallax/c08_a08_a09_backdrop_v002.png (0x0) offset(0.0,0.0)

### C10_A08_A03

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_couloirs/C10_A08_A03/C10_A08_A03.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_couloirs/C10_A08_A03/C10_A08_A03.tmx`
- **Map Size**: 8 x 14 tiles (128 x 224 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - connector_id: C10_A08_A03
  - from_room: A08
  - to_room: A03
  - transition_kind: return_elevator_shaft
  - screen_effect: short_black
  - design_status: corridor_visual_blockout_v003
  - corridor_theme: ascenseur retour — cage étroite, rail cyan, raccourci A07
  - gameplay_width_tiles: 8
  - gameplay_height_tiles: 14
  - elevator_call_interaction: existing normal/ice armor terminal interaction
- **Tilesets** (7):
  - GID 1: ../../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 21: ../../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 24: ../../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 28: ../../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
  - GID 29: ../../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 30: ../../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
- **Layers** (6):
  - [tilelayer] Ground — running surface (visible=True, opacity=1.0)
  - [tilelayer] Structures — corridor shell (visible=True, opacity=1.0)
  - [tilelayer] Details — corridor accents (visible=True, opacity=1.0)
  - [objectgroup] Visuals — props (visible=True, opacity=1.0) - 1 objects
  - [objectgroup] Gameplay — transitions and anchors (visible=True, opacity=1.0) - 2 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 4 objects
- **Collision Objects** (4):
  - Shaft_Side_Left () at (0.0, 0.0) 16.0x224.0
  - Shaft_Side_Right () at (112.0, 0.0) 16.0x224.0
  - Landing_Top () at (16.0, 48.0) 96.0x16.0
  - Landing_Bottom () at (16.0, 176.0) 96.0x16.0
- **Spawn Anchors** (0):
- **Doors/Transitions** (0):
- **Enemies** (0):
- **Image Layers** (1):
  - Background — corridor architecture v002: ../../../visuals/production/Zone01/corridors/C10_A08_A03/Lot02_Parallax/c10_a08_a03_backdrop_v002.png (0x0) offset(0.0,0.0)

### A01

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle01/A01.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle01/A01.tmx`
- **Map Size**: 48 x 20 tiles (768 x 320 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - design_status: draft_review
  - destination: A02
  - intro: One-shot wake capsule opening on first game launch; reuse current approved player sprites only.
  - logical_size: 768x320
  - notes: Room background v002 integrated as a composed backdrop; capsule, terminal and steam remain separate animated assets; map tile guides retained hidden for editing.
  - room_id: A01
  - tile_size: 16x16
  - zone: Zone A — Complexe d’arrivée
- **Tilesets** (10):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 18: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 19: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx ()
  - GID 27: ../../sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx ()
  - GID 31: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 35: ../../tilesets/production/Zone01/terrain/wall_panel_single_16_v001.tsx ()
  - GID 36: ../../sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=True, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 6 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 2 objects
  - [objectgroup] IntroSequence (visible=True, opacity=1.0) - 2 objects
  - [objectgroup] Collision (visible=True, opacity=1.0) - 4 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 1 objects
- **Collision Objects** (3):
  - FloorSolid (Solid) at (0.0, 260.0) 768.0x32.0
  - Platform_A (Platform) at (256.0, 228.0) 64.0x16.0
  - Platform_B (Platform) at (448.0, 212.0) 64.0x16.0
- **Spawn Anchors** (2):
  - PlayerSpawn_A01 at (128.0, 260.0) props: {}
  - A01_From_A02 at (672.0, 228.0) props: {'anchor_id': 'A01_From_A02', 'facing': 'right', 'source_connector': 'A02', 'support_checked': 'true', 'support_y_px': '260'}
- **Doors/Transitions** (2):
  - ExitToA02 at (704.0, 260.0) dest=A02 handoff=None
  - Exit_A02_Trigger at (720.0, 180.0) dest=A02 handoff=room_map
- **Enemies** (0):
- **Image Layers** (2):
  - Background — Décor A01 v002: ../../visuals/production/Zone01/backgrounds/a01_room_backdrop_v002.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling Cables: ../../visuals/production/Zone01/foreground/a01_ceiling_cables_wide_v001.png (0x0) offset(0.0,0.0)

### A02

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle02/A02.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle02/A02.tmx`
- **Map Size**: 24 x 14 tiles (384 x 224 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - door_alignment_revision: v005
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - logical_size: 384x224
  - main_route_requires_double_jump: false
  - main_route_requires_morph_ball: false
  - optional_upgrade_gates: see optional AbilityGate objects
  - room_id: A02
  - starting_abilities: basic movement, run, single jump and ladder
  - tile_size: 16x16
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - zone: Zone 1 — ORPHEUS
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=True, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 18 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0)
  - [objectgroup] Collision (visible=True, opacity=1.0) - 8 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 2 objects
- **Collision Objects** (3):
  - Floor_1 (Solid) at (0.0, 208.0) 128.0x16.0
  - Floor_2 (Solid) at (160.0, 208.0) 96.0x16.0
  - Floor_3 (Solid) at (304.0, 208.0) 80.0x16.0
- **Spawn Anchors** (2):
  - A02_From_A01 at (32.0, 160.0) props: {'anchor_id': 'A02_From_A01', 'facing': 'left', 'source_connector': 'A01', 'support_checked': 'true', 'support_y_px': '192'}
  - A02_From_A03 at (320.0, 112.0) props: {'anchor_id': 'A02_From_A03', 'facing': 'right', 'source_connector': 'A03', 'support_checked': 'true', 'support_y_px': '144'}
- **Doors/Transitions** (5):
  - Exit_1_left at (0.0, 128.0) dest=A01 handoff=room_map
  - DoorVisual_1_left at (0.0, 208.0) dest=A01 handoff=None
  - Exit_2_right at (368.0, 80.0) dest=A03 handoff=room_map
  - DoorVisual_2_right at (320.0, 160.0) dest=A03 handoff=None
  - Platform_5_door_landing at (320.0, 160.0) dest=None handoff=None
- **Enemies** (0):
- **Image Layers** (3):
  - Background — Far Scene A02: ../../visuals/production/Zone01/rooms/Zone01_salle02/lots/Lot02_Parallax/a02_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A02: ../../visuals/production/Zone01/rooms/Zone01_salle02/lots/Lot02_Parallax/a02_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A02: ../../visuals/production/Zone01/rooms/Zone01_salle02/lots/Lot02_Parallax/a02_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A03

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle03/A03.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle03/A03.tmx`
- **Map Size**: 80 x 32 tiles (1280 x 512 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A03
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - logical_size: 1280x512
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - door_alignment_revision: v005
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 88 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 1 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 16 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 3 objects
- **Collision Objects** (1):
  - Floor_1 () at (0.0, 496.0) 1280.0x16.0
- **Spawn Anchors** (5):
  - Elevator_C10_A03_Arrival at (688.0, 80.0) props: {'anchor_id': 'A03_C10_Arrival', 'route': 'C10', 'role': 'arrive_from_A08', 'class': 'SpawnAnchor'}
  - Elevator_C10_A03_Board at (720.0, 80.0) props: {'anchor_id': 'A03_C10_Board', 'route': 'C10', 'role': 'board_for_A08', 'class': 'SpawnAnchor'}
  - A03_From_A02 at (32.0, 448.0) props: {'anchor_id': 'A03_From_A02', 'source_connector': 'A02', 'facing': 'left', 'support_y_px': '480', 'support_checked': 'true', 'class': 'SpawnAnchor'}
  - A03_From_A04 at (128.0, 80.0) props: {'anchor_id': 'A03_From_A04', 'source_connector': 'A04', 'facing': 'down', 'support_y_px': '112', 'support_checked': 'true', 'class': 'SpawnAnchor'}
  - A03_From_A05 at (1216.0, 448.0) props: {'anchor_id': 'A03_From_A05', 'source_connector': 'A05', 'facing': 'right', 'support_y_px': '480', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (11):
  - Exit_1_left at (0.0, 368.0) dest=A02 handoff=room_map
  - DoorVisual_1_left at (0.0, 448.0) dest=A02 handoff=None
  - Exit_2_right at (1264.0, 400.0) dest=A05 handoff=room_map
  - DoorVisual_2_right at (1216.0, 496.0) dest=A05 handoff=None
  - Exit_3_top at (104.0, 0.0) dest=A04 handoff=room_map
  - DoorVisual_3_top at (112.0, 96.0) dest=A04 handoff=None
  - Exit_4_top at (872.0, 0.0) dest=A08 handoff=elevator_station_transfer
  - DoorVisual_4_top at (880.0, 96.0) dest=A08 handoff=None
  - Platform_12_door_landing at (112.0, 96.0) dest=None handoff=None
  - Platform_13_door_landing at (880.0, 96.0) dest=None handoff=None
  - Platform_14_door_landing at (0.0, 448.0) dest=None handoff=None
- **Enemies** (0):
- **Image Layers** (3):
  - Background — Far Scene A03: ../../visuals/production/Zone01/rooms/Zone01_salle03/lots/Lot02_Parallax/a03_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A03: ../../visuals/production/Zone01/rooms/Zone01_salle03/lots/Lot02_Parallax/a03_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A03: ../../visuals/production/Zone01/rooms/Zone01_salle03/lots/Lot02_Parallax/a03_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A04

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle04/A04.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle04/A04.tmx`
- **Map Size**: 28 x 18 tiles (448 x 288 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A04
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - logical_size: 448x288
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - door_alignment_revision: v005
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 22 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 1 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 9 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 1 objects
- **Collision Objects** (2):
  - Floor_1 () at (0.0, 272.0) 80.0x16.0
  - Floor_2 () at (208.0, 272.0) 240.0x16.0
- **Spawn Anchors** (1):
  - A04_From_A03 at (224.0, 224.0) props: {'anchor_id': 'A04_From_A03', 'source_connector': 'A03', 'facing': 'up', 'support_y_px': '256', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (5):
  - Exit_1_bottom at (208.0, 208.0) dest=A03 handoff=room_map
  - DoorVisual_1_bottom at (208.0, 272.0) dest=A03 handoff=None
  - Exit_2_top at (288.0, 0.0) dest=ARCHIVE HAUTE handoff=direct_room_handoff
  - DoorVisual_2_top at (272.0, 96.0) dest=ARCHIVE HAUTE handoff=None
  - Platform_7_door_landing at (272.0, 96.0) dest=None handoff=None
- **Enemies** (0):
- **Image Layers** (3):
  - Background — Far Scene A04: ../../visuals/production/Zone01/rooms/Zone01_salle04/lots/Lot02_Parallax/a04_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A04: ../../visuals/production/Zone01/rooms/Zone01_salle04/lots/Lot02_Parallax/a04_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A04: ../../visuals/production/Zone01/rooms/Zone01_salle04/lots/Lot02_Parallax/a04_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A05

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle05/A05.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle05/A05.tmx`
- **Map Size**: 64 x 20 tiles (1024 x 320 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A05
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - logical_size: 1024x320
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - door_alignment_revision: v005
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 34 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 1 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 10 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 2 objects
- **Collision Objects** (3):
  - Floor_1 () at (0.0, 304.0) 256.0x16.0
  - Floor_2 () at (352.0, 304.0) 256.0x16.0
  - Floor_3 () at (704.0, 304.0) 320.0x16.0
- **Spawn Anchors** (2):
  - A05_From_A03 at (32.0, 256.0) props: {'anchor_id': 'A05_From_A03', 'source_connector': 'A03', 'facing': 'left', 'support_y_px': '288', 'support_checked': 'true', 'class': 'SpawnAnchor'}
  - A05_From_A06 at (960.0, 160.0) props: {'anchor_id': 'A05_From_A06', 'source_connector': 'A06', 'facing': 'right', 'support_y_px': '192', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (5):
  - Exit_1_left at (0.0, 208.0) dest=A03 handoff=room_map
  - DoorVisual_1_left at (0.0, 304.0) dest=A03 handoff=None
  - Exit_2_right at (1008.0, 112.0) dest=A06 handoff=room_map
  - DoorVisual_2_right at (960.0, 208.0) dest=A06 handoff=None
  - Platform_6_door_landing at (960.0, 208.0) dest=None handoff=None
- **Enemies** (1):
  - Enemy_nacre_mite at (96.0, 240.0) props: {'health': '30', 'damage': '8', 'patrol_speed': '60', 'patrol_left': '16', 'patrol_right': '240'}
- **Image Layers** (3):
  - Background — Far Scene A05: ../../visuals/production/Zone01/rooms/Zone01_salle05/lots/Lot02_Parallax/a05_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A05: ../../visuals/production/Zone01/rooms/Zone01_salle05/lots/Lot02_Parallax/a05_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A05: ../../visuals/production/Zone01/rooms/Zone01_salle05/lots/Lot02_Parallax/a05_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A06

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle06/A06.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle06/A06.tmx`
- **Map Size**: 36 x 36 tiles (576 x 576 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A06
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - logical_size: 576x576
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - door_alignment_revision: v005
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 35 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 1 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 11 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 2 objects
- **Collision Objects** (3):
  - Floor_1 () at (0.0, 560.0) 128.0x16.0
  - Floor_2 () at (192.0, 560.0) 96.0x16.0
  - Floor_3 () at (352.0, 560.0) 224.0x16.0
- **Spawn Anchors** (2):
  - A06_From_A05 at (32.0, 416.0) props: {'anchor_id': 'A06_From_A05', 'source_connector': 'A05', 'facing': 'left', 'support_y_px': '448', 'support_checked': 'true', 'class': 'SpawnAnchor'}
  - A06_From_A07 at (512.0, 432.0) props: {'anchor_id': 'A06_From_A07', 'source_connector': 'A07', 'facing': 'right', 'support_y_px': '464', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (6):
  - Exit_1_left at (0.0, 368.0) dest=A05 handoff=room_map
  - DoorVisual_1_left at (0.0, 464.0) dest=A05 handoff=None
  - Exit_2_right at (560.0, 384.0) dest=A07 handoff=room_map
  - DoorVisual_2_right at (512.0, 480.0) dest=A07 handoff=None
  - Platform_7_door_landing at (0.0, 464.0) dest=None handoff=None
  - Platform_8_door_landing at (512.0, 480.0) dest=None handoff=None
- **Enemies** (0):
- **Image Layers** (3):
  - Background — Far Scene A06: ../../visuals/production/Zone01/rooms/Zone01_salle06/lots/Lot02_Parallax/a06_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A06: ../../visuals/production/Zone01/rooms/Zone01_salle06/lots/Lot02_Parallax/a06_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A06: ../../visuals/production/Zone01/rooms/Zone01_salle06/lots/Lot02_Parallax/a06_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A07

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle07/A07.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle07/A07.tmx`
- **Map Size**: 64 x 32 tiles (1024 x 512 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A07
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - logical_size: 1024x512
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - door_alignment_revision: v005
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 64 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 3 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 13 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 2 objects
- **Collision Objects** (1):
  - Floor_1 () at (0.0, 496.0) 1024.0x16.0
- **Spawn Anchors** (2):
  - A07_From_A06 at (32.0, 368.0) props: {'anchor_id': 'A07_From_A06', 'source_connector': 'A06', 'facing': 'left', 'support_y_px': '400', 'support_checked': 'true', 'class': 'SpawnAnchor'}
  - A07_From_A08 at (960.0, 368.0) props: {'anchor_id': 'A07_From_A08', 'source_connector': 'A08', 'facing': 'right', 'support_y_px': '400', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (6):
  - Exit_1_left at (0.0, 320.0) dest=A06 handoff=room_map
  - DoorVisual_1_left at (0.0, 416.0) dest=A06 handoff=None
  - Exit_2_right at (1008.0, 320.0) dest=A08 handoff=room_map
  - DoorVisual_2_right at (960.0, 416.0) dest=A08 handoff=None
  - Platform_11_door_landing at (0.0, 416.0) dest=None handoff=None
  - Platform_12_door_landing at (960.0, 416.0) dest=None handoff=None
- **Enemies** (0):
- **Image Layers** (3):
  - Background — Far Scene A07: ../../visuals/production/Zone01/rooms/Zone01_salle07/lots/Lot02_Parallax/a07_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A07: ../../visuals/production/Zone01/rooms/Zone01_salle07/lots/Lot02_Parallax/a07_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A07: ../../visuals/production/Zone01/rooms/Zone01_salle07/lots/Lot02_Parallax/a07_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A08

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle08/A08.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle08/A08.tmx`
- **Map Size**: 32 x 56 tiles (512 x 896 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A08
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - logical_size: 512x896
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - door_alignment_revision: v005
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 57 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 2 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 15 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 1 objects
- **Collision Objects** (2):
  - Floor_1 () at (0.0, 880.0) 160.0x16.0
  - Floor_2 () at (320.0, 880.0) 192.0x16.0
- **Spawn Anchors** (5):
  - Elevator_A08_ArrivalAnchor at (368.0, 816.0) props: {'anchor_id': 'A08_ElevatorArrival', 'role': 'arrive_from_A09', 'class': 'SpawnAnchor'}
  - Elevator_A08_BoardAnchor at (400.0, 816.0) props: {'anchor_id': 'A08_ElevatorBoard', 'role': 'board_for_A09', 'class': 'SpawnAnchor'}
  - Elevator_C10_A08_Arrival at (80.0, 816.0) props: {'anchor_id': 'A08_C10_Arrival', 'route': 'C10', 'role': 'arrive_from_A03', 'class': 'SpawnAnchor'}
  - Elevator_C10_A08_Board at (112.0, 816.0) props: {'anchor_id': 'A08_C10_Board', 'route': 'C10', 'role': 'board_for_A03', 'class': 'SpawnAnchor'}
  - A08_From_A07 at (32.0, 752.0) props: {'anchor_id': 'A08_From_A07', 'source_connector': 'A07', 'facing': 'left', 'support_y_px': '784', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (7):
  - Exit_1_left at (0.0, 704.0) dest=A07 handoff=room_map
  - DoorVisual_1_left at (0.0, 800.0) dest=A07 handoff=None
  - Exit_2_top at (328.0, 0.0) dest=A09 handoff=elevator_station_transfer
  - DoorVisual_2_top at (336.0, 96.0) dest=A09 handoff=None
  - Exit_3_bottom at (88.0, 816.0) dest=A03 handoff=elevator_station_transfer
  - DoorVisual_3_bottom at (96.0, 880.0) dest=A03 handoff=None
  - Platform_11_door_landing at (0.0, 800.0) dest=None handoff=None
- **Enemies** (0):
- **Image Layers** (3):
  - Background — Far Scene A08: ../../visuals/production/Zone01/rooms/Zone01_salle08/lots/Lot02_Parallax/a08_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A08: ../../visuals/production/Zone01/rooms/Zone01_salle08/lots/Lot02_Parallax/a08_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A08: ../../visuals/production/Zone01/rooms/Zone01_salle08/lots/Lot02_Parallax/a08_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A09

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle09/A09.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle09/A09.tmx`
- **Map Size**: 80 x 24 tiles (1280 x 384 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A09
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_room_layers_backdrop_gameplay_and_collision_review_v006
  - logical_size: 1280x384
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: explicit room-to-room object properties; runtime integration pending
  - door_alignment_revision: v005
  - art_status: room-specific full-frame architecture plus separately layered gameplay composition
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (11):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 55 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0) - 1 objects
  - [objectgroup] Collision (visible=False, opacity=1.0) - 16 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 1 objects
- **Collision Objects** (5):
  - Floor_1 () at (0.0, 368.0) 272.0x16.0
  - Floor_2 () at (336.0, 368.0) 224.0x16.0
  - Floor_3 () at (592.0, 368.0) 32.0x16.0
  - Floor_4 () at (704.0, 368.0) 256.0x16.0
  - Floor_5 () at (1056.0, 368.0) 224.0x16.0
- **Spawn Anchors** (3):
  - Elevator_A09_ArrivalAnchor at (352.0, 304.0) props: {'anchor_id': 'A09_ElevatorArrival', 'role': 'exit_platform', 'class': 'SpawnAnchor'}
  - Elevator_A09_BoardAnchor at (384.0, 304.0) props: {'anchor_id': 'A09_ElevatorBoard', 'role': 'board_for_A08', 'class': 'SpawnAnchor'}
  - A09_From_A10 at (1216.0, 320.0) props: {'anchor_id': 'A09_From_A10', 'source_connector': 'A10', 'facing': 'right', 'support_y_px': '352', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (4):
  - Exit_1_bottom at (472.0, 304.0) dest=A08 handoff=elevator_station_transfer
  - DoorVisual_1_bottom at (496.0, 368.0) dest=A08 handoff=None
  - Exit_2_right at (1264.0, 272.0) dest=A10 handoff=room_map
  - DoorVisual_2_right at (1216.0, 368.0) dest=A10 handoff=None
- **Enemies** (1):
  - Enemy_nacre_mite at (784.0, 304.0) props: {'health': '30', 'damage': '8', 'patrol_speed': '60', 'patrol_left': '720', 'patrol_right': '944'}
- **Image Layers** (3):
  - Background — Far Scene A09: ../../visuals/production/Zone01/rooms/Zone01_salle09/lots/Lot02_Parallax/a09_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A09: ../../visuals/production/Zone01/rooms/Zone01_salle09/lots/Lot02_Parallax/a09_room_backdrop_v001.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A09: ../../visuals/production/Zone01/rooms/Zone01_salle09/lots/Lot02_Parallax/a09_foreground_trim_v002.png (0x0) offset(0.0,0.0)

### A10

- **Path**: `/home/cobras/2DGame_develop_worktree_backup_20261121_165853/assets/maps/Zone01_salle10/A10.tmx`
- **Destination**: `/home/cobras/2DGame_develop_worktree/assets/maps/Zone01_salle10/A10.tmx`
- **Map Size**: 48 x 28 tiles (768 x 448 px)
- **Tile Size**: 16 x 16 px
- **Orientation**: orthogonal, Render Order: right-down
- **Properties**:
  - room_id: A10
  - zone: Zone 1 — ORPHEUS
  - design_status: A01_style_reference_matched_platform_art_open_cavemouth_v008
  - logical_size: 768x448
  - tile_size: 16x16
  - image_alignment: visible layers offset 0,0 and no editor parallax; match A01
  - transition_model: right cave arch triggers loading-bar transition to Zone B; broken left cave wall returns to A10
  - door_alignment_revision: v005
  - zone_b_transition: east_cave_arch_loading_gate_progress_bar
  - art_status: A10 approved visual reference composition with separate collision-backed platforms
  - starting_abilities: basic movement, run, single jump and ladder
  - main_route_requires_morph_ball: false
  - main_route_requires_double_jump: false
  - optional_upgrade_gates: see optional AbilityGate objects
- **Tilesets** (12):
  - GID 1: ../../tilesets/production/Zone01/terrain/terrain_core_v001.tsx ()
  - GID 17: ../../tilesets/production/Zone01/traversal/ladder_core_v001.tsx ()
  - GID 20: ../../tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx ()
  - GID 21: ../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx ()
  - GID 22: ../../sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx ()
  - GID 26: ../../tilesets/production/Zone01/props/crate_standard_v001.tsx ()
  - GID 27: ../../tilesets/production/Zone01/props/generator_v001.tsx ()
  - GID 28: ../../tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx ()
  - GID 29: ../../tilesets/production/Zone01/props/pipe_modules_v001.tsx ()
  - GID 32: ../../sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx ()
  - GID 36: ../../tilesets/production/Zone01/props/debris_scrap_16_v001.tsx ()
  - GID 37: ../../tilesets/production/Zone01/terrain/a10_cavern_platform_lip_v001/a10_cavern_platform_lip_v001.tsx ()
- **Layers** (8):
  - [tilelayer] Ground (visible=True, opacity=1.0)
  - [tilelayer] Structures (visible=True, opacity=1.0)
  - [tilelayer] Ladders (visible=True, opacity=1.0)
  - [tilelayer] Details (visible=False, opacity=1.0)
  - [objectgroup] Gameplay (visible=True, opacity=1.0) - 29 objects
  - [objectgroup] AnimatedProps (visible=True, opacity=1.0)
  - [objectgroup] Collision (visible=False, opacity=1.0) - 8 objects
  - [objectgroup] Connector arrival anchors (visible=True, opacity=1.0) - 1 objects
- **Collision Objects** (3):
  - Floor_1 () at (0.0, 432.0) 240.0x16.0
  - Floor_2 () at (336.0, 432.0) 160.0x16.0
  - Floor_3 () at (592.0, 432.0) 176.0x16.0
- **Spawn Anchors** (2):
  - A10_ReturnSpawn_FromZoneB at (672.0, 352.0) props: {'anchor_id': 'A10_FromZoneB_Return', 'facing': 'left', 'arrival_from': 'ZONE B', 'description': 'Re-entry from the broken cave exit at Zone B’s left wall', 'class': 'SpawnAnchor'}
  - A10_From_A09 at (32.0, 384.0) props: {'anchor_id': 'A10_From_A09', 'source_connector': 'A09', 'facing': 'left', 'support_y_px': '416', 'support_checked': 'true', 'class': 'SpawnAnchor'}
- **Doors/Transitions** (3):
  - Exit_1_left at (0.0, 336.0) dest=A09 handoff=room_map
  - DoorVisual_1_left at (0.0, 432.0) dest=A09 handoff=None
  - Exit_2_right at (704.0, 336.0) dest=ZONE B handoff=loading_room_transition
- **Enemies** (0):
- **Image Layers** (3):
  - Background — Far Scene A10: ../../visuals/production/Zone01/rooms/Zone01_salle10/lots/Lot02_Parallax/a10_background_far_v001.png (0x0) offset(0.0,0.0)
  - Background — Architecture A10: ../../visuals/production/Zone01/rooms/Zone01_salle10/lots/Lot02_Parallax/a10_room_backdrop_open_cavemouth_v002.png (0x0) offset(0.0,0.0)
  - Foreground — Ceiling trim A10: ../../visuals/production/Zone01/rooms/Zone01_salle10/lots/Lot02_Parallax/a10_foreground_trim_v002.png (0x0) offset(0.0,0.0)

## Compatibility Issues

- C08_A08_A09: No spawn anchors found
- C10_A08_A03: No spawn anchors found
- A01: Anchor 'PlayerSpawn_A01' missing anchor_id property
- A02: Door 'Platform_5_door_landing' missing destination/handoff
- A03: Door 'Platform_12_door_landing' missing destination/handoff
- A03: Door 'Platform_13_door_landing' missing destination/handoff
- A03: Door 'Platform_14_door_landing' missing destination/handoff
- A04: Door 'Platform_7_door_landing' missing destination/handoff
- A05: Door 'Platform_6_door_landing' missing destination/handoff
- A06: Door 'Platform_7_door_landing' missing destination/handoff
- A06: Door 'Platform_8_door_landing' missing destination/handoff
- A07: Door 'Platform_11_door_landing' missing destination/handoff
- A07: Door 'Platform_12_door_landing' missing destination/handoff
- A08: Door 'Platform_11_door_landing' missing destination/handoff

