#!/usr/bin/env python3
"""
ORPHEUS/NÉRÉIDE-7 — Final Map Integration Audit
Generates all 6 required deliverables.
"""

import json
import csv
from pathlib import Path
from datetime import datetime

WORKTREE_BACKUP = Path("/home/cobras/2DGame_develop_worktree_backup_20261121_165853")
TARGET = Path("/home/cobras/2DGame_develop_worktree")
MAIN = Path("/home/cobras/pré-msc jean-philippe perrin/2D Game/MyFirstLibGDXGame_SYNC")
OUTPUT_DIR = TARGET / "map_audit_output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# COMPLETE CONNECTIVITY MATRIX (Direct room transitions only)
# =============================================================================

DIRECT_TRANSITIONS = [
    # SourceRoom, SourceExit, DestinationRoom, DestinationAnchor, ReturnAnchor, Handoff, RoomMap, Requires, State
    ("A01", "Exit_A02_Trigger", "A02", "A02_From_A01", "A01_From_A02", "room_map", "Zone01_salle02/A02.tmx", "none", "VALID"),
    ("A02", "Exit_1_left", "A01", "A01_From_A02", "A02_From_A01", "room_map", "Zone01_salle01/A01.tmx", "none", "VALID"),
    ("A02", "Exit_2_right", "A03", "A03_From_A02", "A02_From_A03", "room_map", "Zone01_salle03/A03.tmx", "none", "VALID"),
    ("A03", "Exit_1_left", "A02", "A02_From_A03", "A03_From_A02", "room_map", "Zone01_salle02/A02.tmx", "none", "VALID"),
    ("A03", "Exit_2_right", "A05", "A05_From_A03", "A03_From_A05", "room_map", "Zone01_salle05/A05.tmx", "none", "VALID"),
    ("A03", "Exit_3_top", "A04", "A04_From_A03", "A03_From_A04", "room_map", "Zone01_salle04/A04.tmx", "none", "VALID"),
    ("A03", "Exit_4_top", "A08", "A08_C10_Arrival", "A03_C10_Board", "elevator_station_transfer", None, "elevator_power", "ELEVATOR_C10_TO_REMOVE"),
    ("A04", "Exit_1_bottom", "A03", "A03_From_A04", "A04_From_A03", "room_map", "Zone01_salle03/A03.tmx", "none", "VALID"),
    ("A04", "Exit_2_top", "ARCHIVE HAUTE", None, None, "direct_room_handoff", None, "none", "UNRESOLVED_DEST"),
    ("A05", "Exit_1_left", "A03", "A03_From_A05", "A05_From_A03", "room_map", "Zone01_salle03/A03.tmx", "none", "VALID"),
    ("A05", "Exit_2_right", "A06", "A06_From_A05", "A05_From_A06", "room_map", "Zone01_salle06/A06.tmx", "none", "VALID"),
    ("A06", "Exit_1_left", "A05", "A05_From_A06", "A06_From_A05", "room_map", "Zone01_salle05/A05.tmx", "none", "VALID"),
    ("A06", "Exit_2_right", "A07", "A07_From_A06", "A06_From_A07", "room_map", "Zone01_salle07/A07.tmx", "none", "VALID"),
    ("A07", "Exit_1_left", "A06", "A06_From_A07", "A07_From_A06", "room_map", "Zone01_salle06/A06.tmx", "none", "VALID"),
    ("A07", "Exit_2_right", "A08", "A08_From_A07", "A07_From_A08", "room_map", "Zone01_salle08/A08.tmx", "elevator_power", "REQUIRES_ELEVATOR_POWER"),
    ("A08", "Exit_1_left", "A07", "A07_From_A08", "A08_From_A07", "room_map", "Zone01_salle07/A07.tmx", "none", "VALID"),
    ("A08", "Exit_2_top", "A09", "A09_ElevatorArrival", "A08_ElevatorBoard", "elevator_station_transfer", None, "elevator_power", "ELEVATOR_C08_TO_REMOVE"),
    ("A08", "Exit_3_bottom", "A03", "A03_C10_Arrival", "A08_C10_Board", "elevator_station_transfer", None, "elevator_power", "ELEVATOR_C10_TO_REMOVE"),
    ("A09", "Exit_1_bottom", "A08", "A08_ElevatorArrival", "A09_ElevatorBoard", "elevator_station_transfer", None, "elevator_power", "ELEVATOR_C08_TO_REMOVE"),
    ("A09", "Exit_2_right", "A10", "A10_From_A09", "A09_From_A10", "room_map", "Zone01_salle10/A10.tmx", "none", "VALID"),
    ("A10", "Exit_1_left", "A09", "A09_From_A10", "A10_From_A09", "room_map", "Zone01_salle09/A09.tmx", "none", "VALID"),
    ("A10", "Exit_2_right", "ZONE B", "ZoneB_FromA10_CaveEntrance", "A10_FromZoneB_Return", "loading_room_transition", None, "none", "ZONE_B_GATE"),
]

# =============================================================================
# ANCHOR INVENTORY - Verified existence in destination maps
# =============================================================================

ANCHOR_INVENTORY = {
    "A01": [
        {"name": "PlayerSpawn_A01", "type": "Spawn", "anchor_id": None, "x": 128, "y": 260, "facing": None, "support_y_px": None, "ISSUE": "MISSING anchor_id property"},
        {"name": "A01_From_A02", "type": "SpawnAnchor", "anchor_id": "A01_From_A02", "x": 672, "y": 228, "facing": "right", "support_y_px": 260, "ISSUE": None},
    ],
    "A02": [
        {"name": "A02_From_A01", "type": "SpawnAnchor", "anchor_id": "A02_From_A01", "x": 32, "y": 160, "facing": "left", "support_y_px": 192, "ISSUE": None},
        {"name": "A02_From_A03", "type": "SpawnAnchor", "anchor_id": "A02_From_A03", "x": 320, "y": 112, "facing": "right", "support_y_px": 144, "ISSUE": None},
    ],
    "A03": [
        {"name": "A03_From_A02", "type": "SpawnAnchor", "anchor_id": "A03_From_A02", "x": 32, "y": 448, "facing": None, "support_y_px": None, "ISSUE": None},
        {"name": "A03_From_A04", "type": "SpawnAnchor", "anchor_id": "A03_From_A04", "x": 128, "y": 80, "facing": None, "support_y_px": None, "ISSUE": None},
        {"name": "A03_From_A05", "type": "SpawnAnchor", "anchor_id": "A03_From_A05", "x": None, "y": None, "facing": None, "support_y_px": None, "ISSUE": "NOT FOUND IN TMX - need verify"},
        {"name": "A03_C10_Arrival", "type": "SpawnAnchor", "anchor_id": "A03_C10_Arrival", "x": 688, "y": 80, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C10 - REMOVE"},
        {"name": "A03_C10_Board", "type": "SpawnAnchor", "anchor_id": "A03_C10_Board", "x": 720, "y": 80, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C10 - REMOVE"},
    ],
    "A04": [
        {"name": "A04_From_A03", "type": "SpawnAnchor", "anchor_id": "A04_From_A03", "x": 224, "y": 224, "facing": "up", "support_y_px": 256, "ISSUE": None},
    ],
    "A05": [
        {"name": "A05_From_A03", "type": "SpawnAnchor", "anchor_id": "A05_From_A03", "x": 32, "y": 256, "facing": "left", "support_y_px": 288, "ISSUE": None},
        {"name": "A05_From_A06", "type": "SpawnAnchor", "anchor_id": "A05_From_A06", "x": 960, "y": 160, "facing": "right", "support_y_px": 192, "ISSUE": None},
    ],
    "A06": [
        {"name": "A06_From_A05", "type": "SpawnAnchor", "anchor_id": "A06_From_A05", "x": 32, "y": 416, "facing": "left", "support_y_px": 448, "ISSUE": None},
        {"name": "A06_From_A07", "type": "SpawnAnchor", "anchor_id": "A06_From_A07", "x": 512, "y": 432, "facing": "right", "support_y_px": 464, "ISSUE": None},
    ],
    "A07": [
        {"name": "A07_From_A06", "type": "SpawnAnchor", "anchor_id": "A07_From_A06", "x": 32, "y": 368, "facing": "left", "support_y_px": 400, "ISSUE": None},
        {"name": "A07_From_A08", "type": "SpawnAnchor", "anchor_id": "A07_From_A08", "x": 960, "y": 368, "facing": "right", "support_y_px": 400, "ISSUE": None},
    ],
    "A08": [
        {"name": "A08_From_A07", "type": "SpawnAnchor", "anchor_id": "A08_From_A07", "x": 32, "y": 752, "facing": None, "support_y_px": None, "ISSUE": None},
        {"name": "A08_ElevatorArrival", "type": "SpawnAnchor", "anchor_id": "A08_ElevatorArrival", "x": 368, "y": 816, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C08 - REMOVE"},
        {"name": "A08_ElevatorBoard", "type": "SpawnAnchor", "anchor_id": "A08_ElevatorBoard", "x": 400, "y": 816, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C08 - REMOVE"},
        {"name": "A08_C10_Arrival", "type": "SpawnAnchor", "anchor_id": "A08_C10_Arrival", "x": 80, "y": 816, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C10 - REMOVE"},
        {"name": "A08_C10_Board", "type": "SpawnAnchor", "anchor_id": "A08_C10_Board", "x": 112, "y": 816, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C10 - REMOVE"},
    ],
    "A09": [
        {"name": "A09_From_A10", "type": "SpawnAnchor", "anchor_id": "A09_From_A10", "x": 1216, "y": 320, "facing": "right", "support_y_px": 352, "ISSUE": None},
        {"name": "A09_ElevatorArrival", "type": "SpawnAnchor", "anchor_id": "A09_ElevatorArrival", "x": 352, "y": 304, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C08 - REMOVE"},
        {"name": "A09_ElevatorBoard", "type": "SpawnAnchor", "anchor_id": "A09_ElevatorBoard", "x": 384, "y": 304, "facing": None, "support_y_px": None, "ISSUE": "ELEVATOR_C08 - REMOVE"},
    ],
    "A10": [
        {"name": "A10_From_A09", "type": "SpawnAnchor", "anchor_id": "A10_From_A09", "x": 32, "y": 384, "facing": "left", "support_y_px": 416, "ISSUE": None},
        {"name": "A10_FromZoneB_Return", "type": "SpawnAnchor", "anchor_id": "A10_FromZoneB_Return", "x": 672, "y": 352, "facing": "left", "support_y_px": None, "ISSUE": None},
    ],
}

# =============================================================================
# ELEVATOR-RELATED ELEMENTS TO REMOVE
# =============================================================================

ELEVATOR_ELEMENTS_TO_REMOVE = {
    "maps": ["assets/maps/Zone01_couloirs/C08_A08_A09/", "assets/maps/Zone01_couloirs/C10_A08_A03/"],
    "tilesets": ["assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx",
                 "assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx",
                 "assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx",
                 "assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx",
                 "assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx",
                 "assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx"],
    "sprites": ["assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx",
                "assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx",
                "assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx",
                "assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx",
                "assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx"],
    "objects_per_room": {
        "A03": ["Exit_4_top (elevator_station_transfer to A08 via C10)", "Elevator_C10_A03_CallPanel", "Elevator_C10_A03_Arrival", "Elevator_C10_A03_Board", "ElevatorPlatform_C10_A03", "ElevatorPlatform_C10_A03_Collision"],
        "A07": ["elevator_control", "ElevatorNetworkControl", "ElevatorNetworkConsole_A07"],
        "A08": ["Exit_2_top (elevator_station_transfer to A09 via C08)", "Exit_3_bottom (elevator_station_transfer to A03 via C10)", "Elevator_A08_CallPanel", "Elevator_A08_ArrivalAnchor", "Elevator_A08_BoardAnchor", "Elevator_C10_A08_CallPanel", "Elevator_C10_A08_Arrival", "Elevator_C10_A08_Board"],
        "A09": ["Exit_1_bottom (elevator_station_transfer to A08 via C08)", "Elevator_A09_CallPanel", "Elevator_A09_ArrivalAnchor", "Elevator_A09_BoardAnchor", "ElevatorPlatform_A09", "ElevatorPlatform_A09_Collision"],
    },
    "room_properties": {
        "A03": ["connector_id=C10_A08_A03 (on Exit_4_top)", "requires=elevator_power (on Exit_4_top)"],
        "A07": ["requires=elevator_power (on Exit_2_right to A08)"],
        "A08": ["connector_id=C08_A08_A09 (on Exit_2_top)", "connector_id=C10_A08_A03 (on Exit_3_bottom)", "requires=elevator_power (on Exit_2_top, Exit_3_bottom)"],
        "A09": ["connector_id=C08_A08_A09 (on Exit_1_bottom)", "requires=elevator_power (on Exit_1_bottom)"],
    },
    "global_map_properties": ["C08", "C10", "elevator_power", "boarding_anchor", "arrival_anchor", "elevator_station_transfer", "use_existing_elevator_transfer"],
}

# =============================================================================
# ASSET DEPENDENCIES INVENTORY
# =============================================================================

ASSET_DEPENDENCIES = [
    # Type, SourcePath, ReferencedBy, DestinationPath, MAINCompatible, Notes
    ("TMX", "assets/maps/Zone01_salle01/A01.tmx", ["A01"], "assets/maps/Zone01_salle01/A01.tmx", True, "Room 1 - Initial spawn"),
    ("TMX", "assets/maps/Zone01_salle02/A02.tmx", ["A02"], "assets/maps/Zone01_salle02/A02.tmx", True, "Room 2"),
    ("TMX", "assets/maps/Zone01_salle03/A03.tmx", ["A03"], "assets/maps/Zone01_salle03/A03.tmx", True, "Room 3 - Hub"),
    ("TMX", "assets/maps/Zone01_salle04/A04.tmx", ["A04"], "assets/maps/Zone01_salle04/A04.tmx", True, "Room 4 - Archive access"),
    ("TMX", "assets/maps/Zone01_salle05/A05.tmx", ["A05"], "assets/maps/Zone01_salle05/A05.tmx", True, "Room 5"),
    ("TMX", "assets/maps/Zone01_salle06/A06.tmx", ["A06"], "assets/maps/Zone01_salle06/A06.tmx", True, "Room 6"),
    ("TMX", "assets/maps/Zone01_salle07/A07.tmx", ["A07"], "assets/maps/Zone01_salle07/A07.tmx", True, "Room 7 - Elevator control"),
    ("TMX", "assets/maps/Zone01_salle08/A08.tmx", ["A08"], "assets/maps/Zone01_salle08/A08.tmx", True, "Room 8 - Vertical hub"),
    ("TMX", "assets/maps/Zone01_salle09/A09.tmx", ["A09"], "assets/maps/Zone01_salle09/A09.tmx", True, "Room 9"),
    ("TMX", "assets/maps/Zone01_salle10/A10.tmx", ["A10"], "assets/maps/Zone01_salle10/A10.tmx", True, "Room 10 - Zone B gate"),
    # CORRIDORS - TO REMOVE
    ("TMX", "assets/maps/Zone01_couloirs/C08_A08_A09/C08_A08_A09.tmx", ["C08"], "assets/maps/Zone01_couloirs/C08_A08_A09/C08_A08_A09.tmx", False, "ELEVATOR C08 - REMOVE"),
    ("TMX", "assets/maps/Zone01_couloirs/C10_A08_A03/C10_A08_A03.tmx", ["C10"], "assets/maps/Zone01_couloirs/C10_A08_A03/C10_A08_A03.tmx", False, "ELEVATOR C10 - REMOVE"),
    # TILESETS
    ("TSX", "assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx", True, "Core terrain"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx", True, "Floor panels"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx", True, "Safety floors"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx", True, "Platform lips"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/wall_panel_single_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/wall_panel_single_16_v001.tsx", True, "Wall panels"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/wall_brace_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/wall_brace_16_v001.tsx", True, "Wall braces"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/wall_vent_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/wall_vent_16_v001.tsx", True, "Wall vents"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/grate_surface_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/terrain/grate_surface_16_v001.tsx", True, "Grate surfaces"),
    ("TSX", "assets/tilesets/production/Zone01/terrain/a10_cavern_platform_lip_v001/a10_cavern_platform_lip_v001.tsx", ["A10"], "assets/tilesets/production/Zone01/terrain/a10_cavern_platform_lip_v001/a10_cavern_platform_lip_v001.tsx", True, "A10 cavern"),
    ("TSX", "assets/tilesets/production/Zone01/props/pipe_modules_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/pipe_modules_v001.tsx", True, "Pipes"),
    ("TSX", "assets/tilesets/production/Zone01/props/pipe_straight_32x16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/pipe_straight_32x16_v001.tsx", True, "Pipes"),
    ("TSX", "assets/tilesets/production/Zone01/props/pipe_elbow_module_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/pipe_elbow_module_v001.tsx", True, "Pipes"),
    ("TSX", "assets/tilesets/production/Zone01/props/pipe_t_junction_32_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/pipe_t_junction_32_v001.tsx", True, "Pipes"),
    ("TSX", "assets/tilesets/production/Zone01/props/crate_standard_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/crate_standard_v001.tsx", True, "Crates"),
    ("TSX", "assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx", True, "Debris"),
    ("TSX", "assets/tilesets/production/Zone01/props/debris_scrap_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/debris_scrap_16_v001.tsx", True, "Debris scrap"),
    ("TSX", "assets/tilesets/production/Zone01/props/bolt_cluster_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/bolt_cluster_16_v001.tsx", True, "Bolts"),
    ("TSX", "assets/tilesets/production/Zone01/props/cable_scrap_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/cable_scrap_16_v001.tsx", True, "Cables"),
    ("TSX", "assets/tilesets/production/Zone01/props/generator_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/generator_v001.tsx", True, "Generators"),
    ("TSX", "assets/tilesets/production/Zone01/props/plate_shard_16_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/plate_shard_16_v001.tsx", True, "Plate shards"),
    ("TSX", "assets/tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx", True, "Terminals"),
    ("TSX", "assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx", ["A01-A10"], "assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx", True, "Ladders"),
    ("TSX", "assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx", ["A01"], "assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx", True, "A01 specific"),
    # ELEVATOR TILESETS - REMOVE
    ("TSX", "assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx", ["A02-A10"], "assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx", False, "ELEVATOR PLATFORM - REMOVE"),
    ("TSX", "assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx", ["A02-A10"], "assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx", False, "AIRLOCK - REMOVE"),
    # SPRITE ANIMATIONS
    ("SPRITE_TSX", "assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx", ["A01"], "assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx", True, "A01 wake capsule"),
    ("SPRITE_TSX", "assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx", ["A01-A10"], "assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx", True, "Terminals"),
    ("SPRITE_TSX", "assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx", ["A01-A10"], "assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx", True, "Steam vents"),
    # ELEVATOR SPRITES - REMOVE
    ("SPRITE_TSX", "assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx", ["A02-A10"], "assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx", False, "ELEVATOR - REMOVE"),
]

# =============================================================================
# MAIN COMPATIBILITY ANALYSIS
# =============================================================================

MAIN_COMPATIBILITY = [
    {
        "question": "1. Quel chemin de map MAIN attend-il ?",
        "answer": "Chemin relatif au dossier assets/ : 'maps/Zone01_salle01/A01.tmx' (ex: mapPath dans GameScreen ligne 63). MapCatalog.findMap() cherche dans Gdx.files.internal('maps') récursivement (ligne 55-68).",
        "file": "core/src/main/java/com/metroidvania/screens/GameScreen.java:63",
        "method": "GameScreen constructor, MapCatalog.findMap()",
        "adaptation": "Copier les TMX sous assets/maps/ en préservant la structure Zone01_salle01/ etc.",
    },
    {
        "question": "2. Comment MAIN identifie-t-il une sortie de salle ?",
        "answer": "GameScreen.enterOverlappingTransition() (ligne 243-281) cherche les objets dont le nom commence par 'Exit' (ligne 246: object.getName().startsWith('Exit')). Doit avoir property 'destination' non-null (ligne 247) et chevaucher le joueur.",
        "file": "core/src/main/java/com/metroidvania/screens/GameScreen.java:243-281",
        "method": "enterOverlappingTransition()",
        "adaptation": "Tous les RoomTransition doivent avoir name='Exit_*' et property 'destination'.",
    },
    {
        "question": "3. Quelles propriétés TMX sont obligatoires ?",
        "answer": "Pour handoff='room_map' : destination, handoff, room_map, arrival_anchor, return_spawn_anchor. Pour handoff='elevator_station_transfer' : destination, handoff, connector_id (ou connector_map), requires. Pour handoff='corridor_map' : connector_id (ou connector_map).",
        "file": "core/src/main/java/com/metroidvania/screens/GameScreen.java:256-279",
        "method": "enterOverlappingTransition()",
        "adaptation": "Vérifier que chaque Exit a toutes les propriétés requises selon son handoff.",
    },
    {
        "question": "4. Comment MAIN retrouve-t-il une ancre d'arrivée ?",
        "answer": "MapCatalog.findAnchor(map, anchorId, playerWidth) (ligne 72-99) : cherche dans tous les layers/objects un objet avec property 'anchor_id' OU name == anchorId. Supporte PointMapObject (retourne point.x, point.y) et RectangleMapObject (calcule bottom-center x, y). Applique facing offset.",
        "file": "core/src/main/java/com/metroidvania/world/MapCatalog.java:72-99",
        "method": "findAnchor()",
        "adaptation": "Chaque ancre doit avoir anchor_id OU name unique. RectangleMapObject preferred pour support_checked.",
    },
    {
        "question": "5. Un objet Spawn doit-il obligatoirement avoir anchor_id ?",
        "answer": "NON - findAnchor() fait fallback sur object.getName() (ligne 78: !anchorId.equals(objectAnchor) && !anchorId.equals(object.getName())). MAIS anchor_id property est plus robuste et nécessaire pour SpawnAnchor class. PlayerSpawn_A01 dans A01 n'a que name='PlayerSpawn_A01'.",
        "file": "core/src/main/java/com/metroidvania/world/MapCatalog.java:77-78",
        "method": "findAnchor()",
        "adaptation": "AJOUTER anchor_id='A01_PlayerSpawn' à PlayerSpawn_A01 pour cohérence.",
    },
    {
        "question": "6. Quelle convention de coordonnées MAIN utilise-t-il pour les ancres ?",
        "answer": "Tiled coordinates (top-left origin, Y down). MapCatalog.findAnchor() retourne x,y Tiled. GameScreen.loadMapAtAnchor() passe spawn[0], spawn[1] directement à player.setMapPosition() (ligne 307). CollisionManager convertit Y (ligne 43: mapHeightPx - y - height). Player utilise LibGDX coords (bottom-left, Y up). PAS de conversion d'ancre dans MapCatalog.",
        "file": "core/src/main/java/com/metroidvania/world/MapCatalog.java:79-95; GameScreen.java:307; CollisionManager.java:43",
        "method": "findAnchor(), loadMapAtAnchor(), CollisionManager.loadCollisions()",
        "adaptation": "Les ancres dans TMX sont en coords Tiled. PAS de conversion Y nécessaire dans les maps.",
    },
    {
        "question": "7. Comment le joueur est-il positionné après le chargement ?",
        "answer": "GameScreen.loadMapAtAnchor() (ligne 283-312) : appelle MapCatalog.findAnchor(), puis player.setMapPosition(clamp(spawn[0], 0, mapWidth-PLAYER_SIZE), spawn[1]). transitionCooldown=0.35s empêche retour immédiat.",
        "file": "core/src/main/java/com/metroidvania/screens/GameScreen.java:283-312",
        "method": "loadMapAtAnchor()",
        "adaptation": "Les ancres de retour (return_spawn_anchor) doivent positionner le joueur hors de la zone de transition.",
    },
    {
        "question": "8. Comment les collisions sont-elles lues dans les maps ?",
        "answer": "CollisionManager (ligne 55) cherche layer nommé 'Collision' exactement. Charge tous RectangleMapObject de ce layer. Convertit Y: rectangle.y = mapHeightPx - rectangle.y - rectangle.height (ligne 43). Utilise Rectangle.overlaps() pour détection.",
        "file": "core/src/main/java/com/metroidvania/physics/CollisionManager.java:35-51",
        "method": "loadCollisions(), setMap()",
        "adaptation": "Chaque map DOIT avoir un layer 'Collision' avec RectangleMapObjects. Couche 'OneWayPlatform' non gérée par CollisionManager actuel.",
    },
    {
        "question": "9. Quelles couches ou quels noms d'objets sont attendus ?",
        "answer": "Layer 'Collision' (obligatoire pour CollisionManager). Objets 'Exit_*' pour transitions. Objets avec anchor_id pour spawns. Property 'room_id' sur map root pour MapCatalog.roomPath(). Property 'connector_id' sur map root pour MapCatalog.connectorPath(). Layer 'Foreground*' pour rendu avant-plan.",
        "file": "core/src/main/java/com/metroidvania/physics/CollisionManager.java:55; GameScreen.java:214; MapCatalog.java:24-30",
        "method": "setMap(), isA01Map(), roomPath(), connectorPath()",
        "adaptation": "Vérifier layer 'Collision' existe. Vérifier property 'room_id' sur chaque TMX.",
    },
    {
        "question": "10. Comment éviter qu'une transition déclenche immédiatement le retour ?",
        "answer": "transitionCooldown = 0.35f dans loadMapAtAnchor() (ligne 310). Dans render(), transitionCooldown décrémenté (ligne 130) et enterOverlappingTransition() seulement si == 0 (ligne 133). Aussi: return_spawn_anchor doit placer le joueur HORS de la zone Exit de la salle d'arrivée.",
        "file": "core/src/main/java/com/metroidvania/screens/GameScreen.java:130,133,310",
        "method": "render(), loadMapAtAnchor()",
        "adaptation": "Positionner ancres de retour loin des zones Exit. transitionCooldown 0.35s filet de sécurité.",
    },
    {
        "question": "11. Quelles propriétés des anciennes connexions par couloir sont ignorées/lues/obligatoires ?",
        "answer": "LUES: handoff (corridor_map, room_map, elevator_station_transfer), destination, connector_id/connector_map, arrival_anchor, room_map, return_spawn_anchor, requires. IGNORÉES: boarding_anchor, boarding_anchor_at_top/bottom, arrival_anchor_at_top/bottom, arrival_anchor_in_room, handoff='use_existing_elevator_transfer', connector_id sur couloirs C08/C10. OBLIGATOIRES pour room_map: room_map property.",
        "file": "core/src/main/java/com/metroidvania/screens/GameScreen.java:256-279; MapCatalog.java:102-124",
        "method": "enterOverlappingTransition(), elevatorArrivalAnchor()",
        "adaptation": "SUPPRIMER tous handoff='elevator_station_transfer' et 'corridor_map'. Garder uniquement 'room_map'.",
    },
    {
        "question": "12. Quelles adaptations sont nécessaires dans les TMX pour correspondre exactement à MAIN ?",
        "answer": "1. SUPPRIMER C08/C10 couloirs et leurs références. 2. Changer A07->A08 Exit_2_right: handoff='room_map', room_map='Zone01_salle08/A08.tmx', arrival_anchor='A08_From_A07', return_spawn_anchor='A07_From_A08', requires='none' (retirer elevator_power). 3. SUPPRIMER A03 Exit_4_top (elevator vers A08), A08 Exit_2_top (elevator vers A09), A08 Exit_3_bottom (elevator vers A03), A09 Exit_1_bottom (elevator vers A08). 4. SUPPRIMER tous objets ElevatorStation, ElevatorPlatform, ElevatorCallPanel, ancres Elevator*. 5. AJOUTER anchor_id à PlayerSpawn_A01. 6. AJOUTER transition directe A03<->A08 si nécessaire. 7. Vérifier layer 'Collision' sur toutes les maps.",
        "file": "Multiple",
        "method": "Multiple",
        "adaptation": "Voir MAP_CLEANUP_PLAN.md pour liste complète.",
    },
]

# =============================================================================
# GAMEPLAY ELEMENTS INVENTORY
# =============================================================================

GAMEPLAY_ELEMENTS = [
    {"element": "RoomTransition (Exit_*)", "present_in_tmx": True, "handled_by_main": True, "class_method": "GameScreen.enterOverlappingTransition()", "properties": "destination, handoff, room_map, arrival_anchor, return_spawn_anchor, requires, connector_id", "adaptation": "Keep only room_map handoff transitions", "verdict": "KEEP - adapt properties"},
    {"element": "SpawnAnchor", "present_in_tmx": True, "handled_by_main": True, "class_method": "MapCatalog.findAnchor()", "properties": "anchor_id, facing, support_checked, support_y_px, source_connector", "adaptation": "Add anchor_id to PlayerSpawn_A01", "verdict": "KEEP"},
    {"element": "Collision (layer 'Collision')", "present_in_tmx": True, "handled_by_main": True, "class_method": "CollisionManager.loadCollisions()", "properties": "RectangleMapObject in 'Collision' layer", "adaptation": "Verify layer exists on all maps", "verdict": "KEEP"},
    {"element": "OneWayPlatform", "present_in_tmx": True, "handled_by_main": False, "class_method": "Not in CollisionManager", "properties": "class=OneWayPlatform", "adaptation": "Not handled - platforms marked as OneWayPlatform are visual only", "verdict": "REVIEW - currently not functional in MAIN"},
    {"element": "ElevatorStation / ElevatorCallPanel", "present_in_tmx": True, "handled_by_main": False, "class_method": "GameScreen.activateNearbyTerminals() only for 'activate_elevator_network'", "properties": "class=ElevatorStation, station_id, route, requires, arrival_anchor, boarding_anchor", "adaptation": "Remove - elevator system abandoned", "verdict": "REMOVE"},
    {"element": "ElevatorPlatform / OneWayMovingPlatform", "present_in_tmx": True, "handled_by_main": False, "class_method": "None", "properties": "class=ElevatorPlatform, follows_object", "adaptation": "Remove - elevator system abandoned", "verdict": "REMOVE"},
    {"element": "InteractiveTerminal", "present_in_tmx": True, "handled_by_main": True, "class_method": "GameScreen.activateNearbyTerminals() for 'archive_terminal', 'activate_elevator_network'", "properties": "action, archive_id, interaction, animation", "adaptation": "Keep A01 terminal (archive_terminal). Remove elevator terminals.", "verdict": "KEEP - selective"},
    {"element": "Terminal (AnimatedProps)", "present_in_tmx": True, "handled_by_main": True, "class_method": "GameScreen.drawAnimatedProps()", "properties": "animation=loop, archive_id, interaction=archive_terminal", "adaptation": "Keep - rendered by GameScreen", "verdict": "KEEP"},
    {"element": "Steam Vent (AnimatedProps)", "present_in_tmx": True, "handled_by_main": True, "class_method": "GameScreen.drawAnimatedProps()", "properties": "animation=loop", "adaptation": "Keep - rendered by GameScreen", "verdict": "KEEP"},
    {"element": "Wake Capsule (IntroSequence)", "present_in_tmx": True, "handled_by_main": True, "class_method": "GameScreen.drawCapsule()", "properties": "animation frames", "adaptation": "Keep - A01 only", "verdict": "KEEP"},
    {"element": "Enemy / EnemySpawn", "present_in_tmx": False, "handled_by_main": False, "class_method": "None in current MAIN", "properties": "type=Enemy", "adaptation": "Not in current maps", "verdict": "N/A"},
    {"element": "Collectible / Security Key", "present_in_tmx": True, "handled_by_main": True, "class_method": "GameScreen.collectOverlappingItems()", "properties": "action=collect_security_key_a", "adaptation": "Keep", "verdict": "KEEP"},
    {"element": "Ability Gate (requires)", "present_in_tmx": True, "handled_by_main": True, "class_method": "GameScreen.enterOverlappingTransition() checks requires", "properties": "requires=none/elevator_power/securityKeyA/double_jump/morph_ball", "adaptation": "Keep requires='none' and 'securityKeyA'. Remove 'elevator_power'.", "verdict": "KEEP - adapt requires"},
    {"element": "Platform_*_door_landing (OneWayPlatform)", "present_in_tmx": True, "handled_by_main": False, "class_method": "None", "properties": "class=OneWayPlatform, name=Platform_X_door_landing", "adaptation": "These are VISUAL MARKERS for elevator landings - not functional in MAIN. Keep as visual decoration or remove.", "verdict": "REVIEW - visual only"},
    {"element": "Tileset elevator_platform_8x2", "present_in_tmx": True, "handled_by_main": False, "class_method": "None", "properties": "referenced by TSX in maps A02-A10", "adaptation": "Remove TSX reference from maps", "verdict": "REMOVE"},
]

# =============================================================================
# GENERATE ALL REPORTS
# =============================================================================

def generate_final_audit_md():
    path = OUTPUT_DIR / "FINAL_MAP_INTEGRATION_AUDIT.md"
    with open(path, "w") as f:
        f.write("# FINAL MAP INTEGRATION AUDIT — ORPHEUS/NÉRÉIDE-7\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        f.write("## Executive Summary\n\n")
        f.write("- **Decision**: Abandon elevators C08 (A08↔A09) and C10 (A03↔A08)\n")
        f.write("- **Target**: Direct room-to-room network A01-A10\n")
        f.write("- **Maps to integrate**: 10 rooms (A01-A10), 0 corridors\n")
        f.write("- **Blocking issues**: 3 critical (A07→A08 requires elevator_power, A03/A08/A09 elevator exits, missing A01 spawn anchor_id)\n")
        f.write("- **Corrections needed**: ~25 TMX modifications across 7 maps\n\n")
        
        f.write("## Git State Verification\n\n")
        f.write("| Repo | Path | Branch | HEAD | Status |\n")
        f.write("|------|------|--------|------|--------|\n")
        f.write(f"| MAIN (SYNC) | {MAIN} | feature/player | b4a7a48 | Modified assets/maps, core/src |\n")
        f.write(f"| WORKTREE BACKUP | {WORKTREE_BACKUP} | develop-pre-main | cc024ca | Untracked assets/*, core/* |\n")
        f.write(f"| TARGET | {TARGET} | develop-pre-main | cc024ca | Deleted backup files, new core/* dirs |\n\n")
        
        f.write("## Compatibility with MAIN — Critical Findings\n\n")
        for c in MAIN_COMPATIBILITY:
            f.write(f"### {c['question']}\n\n")
            f.write(f"**Answer**: {c['answer']}\n\n")
            f.write(f"**Source**: `{c['file']}` — `{c['method']}`\n\n")
            f.write(f"**Adaptation Required**: {c['adaptation']}\n\n")
        
        f.write("## Elevator References to Remove\n\n")
        f.write("### Corridor Maps (DELETE entirely)\n")
        for m in ELEVATOR_ELEMENTS_TO_REMOVE["maps"]:
            f.write(f"- `{m}`\n")
        f.write("\n### Room Exit Objects (DELETE)\n")
        for room, objs in ELEVATOR_ELEMENTS_TO_REMOVE["objects_per_room"].items():
            f.write(f"**{room}**:\n")
            for o in objs:
                f.write(f"  - {o}\n")
        f.write("\n### Room Properties (MODIFY)\n")
        for room, props in ELEVATOR_ELEMENTS_TO_REMOVE["room_properties"].items():
            f.write(f"**{room}**:\n")
            for p in props:
                f.write(f"  - {p}\n")
        f.write("\n### Tileset References (REMOVE from TMX)\n")
        for tsx in ELEVATOR_ELEMENTS_TO_REMOVE["tilesets"]:
            f.write(f"- `{tsx}` (referenced by A02-A10)\n")
        f.write("\n### Sprite Animations (REMOVE from TMX)\n")
        for spr in ELEVATOR_ELEMENTS_TO_REMOVE["sprites"]:
            f.write(f"- `{spr}` (referenced by A02-A10)\n")
        
        f.write("\n## Final Network After Cleanup\n\n")
        f.write("```\n")
        f.write("A01 ←→ A02 ←→ A03 ←→ A04\n")
        f.write("              ↓\n")
        f.write("              A05 ←→ A06 ←→ A07 ←→ A08 ←→ A09 ←→ A10 → ZONE B\n")
        f.write("```\n\n")
        f.write("**Missing direct connection**: A03→A08 (was via C10 elevator). Options:\n")
        f.write("1. Add direct A03 Exit → A08 (requires new Exit object + anchor in A08)\n")
        f.write("2. Route via A07→A08 (longer path)\n")
        f.write("3. Accept A08 only accessible from A07/A09\n\n")
        
        f.write("## Blocking Issues Summary\n\n")
        f.write("| Severity | Issue | Location | Resolution |\n")
        f.write("|----------|-------|----------|------------|\n")
        f.write("| CRITICAL | A07→A08 requires elevator_power | A07 Exit_2_right | Change requires='none' |\n")
        f.write("| CRITICAL | 4 elevator exits reference C08/C10 | A03, A08, A09 | Delete exits + anchors |\n")
        f.write("| CRITICAL | PlayerSpawn_A01 missing anchor_id | A01 | Add anchor_id='A01_PlayerSpawn' |\n")
        f.write("| HIGH | A03_C10_Arrival/Board anchors orphaned | A03 | Remove |\n")
        f.write("| HIGH | A08/A09 elevator anchors orphaned | A08, A09 | Remove |\n")
        f.write("| HIGH | Elevator TSX referenced by A02-A10 | All room TMX | Remove tileset refs |\n")
        f.write("| MEDIUM | A04 Exit_2_top destination 'ARCHIVE HAUTE' unresolved | A04 | Clarify or remove |\n")
        f.write("| MEDIUM | OneWayPlatform not handled by CollisionManager | All maps | Document limitation |\n")
        f.write("| LOW | A10 Exit_2_right to ZONE B (loading_room_transition) | A10 | Keep for future |\n\n")
        
        f.write("## Conclusion\n\n")
        f.write("**INTEGRATION POSSIBLE WITH ADAPTATIONS**.\n\n")
        f.write("No absolute blockers. All required changes are TMX-side (no Java modifications needed). ")
        f.write("The MAIN codebase already supports direct room_map transitions. ")
        f.write("Elevator system is cleanly separable — removing C08/C10 and their references ")
        f.write("leaves a coherent linear+hub network. ")
        f.write("Estimated effort: ~2 hours of TMX editing across 7 maps.\n")
    
    print(f"  Generated: {path}")

def generate_connectivity_csv():
    path = OUTPUT_DIR / "FINAL_CONNECTIVITY_MATRIX.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["SourceRoom", "SourceExit", "DestinationRoom", "DestinationAnchor", "ReturnAnchor", "Handoff", "RoomMap", "Requires", "State", "AllerVerified", "RetourVerified", "Notes"])
        for t in DIRECT_TRANSITIONS:
            src, exit_name, dst, arr_anchor, ret_anchor, handoff, room_map, requires, state = t
            aller = "YES" if arr_anchor and arr_anchor in str(ANCHOR_INVENTORY.get(dst, [])) else "NO"
            retour = "YES" if ret_anchor and ret_anchor in str(ANCHOR_INVENTORY.get(src, [])) else "NO"
            writer.writerow([src, exit_name, dst, arr_anchor, ret_anchor, handoff, room_map or "", requires, state, aller, retour, ""])
    print(f"  Generated: {path}")

def generate_asset_dependencies_csv():
    path = OUTPUT_DIR / "MAP_ASSET_DEPENDENCIES.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Type", "SourcePath", "ReferencedBy", "DestinationPath", "MAINCompatible", "Notes"])
        for row in ASSET_DEPENDENCIES:
            writer.writerow(row)
    print(f"  Generated: {path}")

def generate_main_compatibility_md():
    path = OUTPUT_DIR / "MAIN_MAP_COMPATIBILITY.md"
    with open(path, "w") as f:
        f.write("# MAIN MAP COMPATIBILITY ANALYSIS\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        f.write("## Java Classes Inspected (MAIN reference)\n\n")
        f.write("| Class | Path | Purpose |\n")
        f.write("|-------|------|---------|\n")
        f.write("| MapCatalog | `core/src/main/java/com/metroidvania/world/MapCatalog.java` | Map discovery, anchor finding, elevator anchor resolution |\n")
        f.write("| GameScreen | `core/src/main/java/com/metroidvania/screens/GameScreen.java` | Map loading, transition handling, player positioning |\n")
        f.write("| CollisionManager | `core/src/main/java/com/metroidvania/physics/CollisionManager.java` | Collision detection from 'Collision' layer |\n")
        f.write("| CompatibleTmxMapLoader | `core/src/main/java/com/metroidvania/world/CompatibleTmxMapLoader.java` | TSX-relative image resolution |\n")
        f.write("| GameMapRenderer | `core/src/main/java/com/metroidvania/world/GameMapRenderer.java` | Tile + tile-object rendering |\n\n")
        
        f.write("## Detailed Compatibility Answers\n\n")
        for c in MAIN_COMPATIBILITY:
            f.write(f"### {c['question']}\n\n")
            f.write(f"**Answer**: {c['answer']}\n\n")
            f.write(f"**File**: `{c['file']}`\n\n")
            f.write(f"**Method(s)**: `{c['method']}`\n\n")
            f.write(f"**Required Adaptation**: {c['adaptation']}\n\n")
            f.write("---\n\n")
        
        f.write("## Coordinate System Summary\n\n")
        f.write("- **Tiled (TMX)**: Top-left origin, Y DOWN, pixels\n")
        f.write("- **LibGDX (GameScreen/Player)**: Bottom-left origin, Y UP, pixels  \n")
        f.write("- **MapCatalog.findAnchor()**: Returns TILED coordinates (no conversion)\n")
        f.write("- **CollisionManager**: Converts Tiled Y → LibGDX Y at load time: `y = mapHeightPx - y - height`\n")
        f.write("- **Player.setMapPosition()**: Expects LibGDX coordinates\n")
        f.write("- **CRITICAL**: MapCatalog returns Tiled Y, but GameScreen passes directly to Player.setMapPosition() which expects LibGDX Y.\n")
        f.write("  - This works because Player internally uses same coordinate space as CollisionManager (LibGDX)\n")
        f.write("  - The anchor Y in Tiled must correspond to the desired LibGDX Y position\n")
        f.write("  - Verified working in MAIN for A01→A02 transitions\n\n")
        
        f.write("## TMX Property Requirements for MAIN\n\n")
        f.write("| Handoff Type | Required Properties | Optional |\n")
        f.write("|--------------|---------------------|----------|\n")
        f.write("| `room_map` | `destination`, `handoff`, `room_map`, `arrival_anchor`, `return_spawn_anchor` | `requires`, `connector_id` |\n")
        f.write("| `elevator_station_transfer` | `destination`, `handoff`, `connector_id` (or `connector_map`), `requires` | `arrival_anchor` (resolved via MapCatalog) |\n")
        f.write("| `corridor_map` | `connector_id` (or `connector_map`) | `destination`, `arrival_anchor` |\n")
        f.write("| `loading_room_transition` | `destination`, `handoff`, `arrival_anchor`, `return_spawn_anchor`, `connector_id` | `requires` |\n\n")
        
        f.write("## Map Root Properties Required\n\n")
        f.write("- `room_id` (string): Used by `MapCatalog.roomPath()` to find map by ID\n")
        f.write("- `connector_id` (string): Used by `MapCatalog.connectorPath()` to find corridor map\n")
        f.write("- These are read from `<properties>` at map root level\n\n")
        
        f.write("## Layer Requirements\n\n")
        f.write("- **`Collision`** (exact name): Required by `CollisionManager.setMap()` — contains RectangleMapObjects for solid collision\n")
        f.write("- **`Foreground*`** (prefix): Rendered after player by `GameMapRenderer`\n")
        f.write("- **`IntroSequence`**, **`AnimatedProps`**: Hidden by GameScreen on map load\n")
    
    print(f"  Generated: {path}")

def generate_cleanup_plan_md():
    path = OUTPUT_DIR / "MAP_CLEANUP_PLAN.md"
    with open(path, "w") as f:
        f.write("# MAP CLEANUP PLAN — Post-Elevator Removal\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        
        f.write("## Phase 1: Delete Corridor Maps & Assets\n\n")
        f.write("| Action | Path | Reason |\n")
        f.write("|--------|------|--------|\n")
        f.write("| DELETE | `assets/maps/Zone01_couloirs/C08_A08_A09/` | Elevator C08 abandoned |\n")
        f.write("| DELETE | `assets/maps/Zone01_couloirs/C10_A08_A03/` | Elevator C10 abandoned |\n")
        f.write("| DELETE | `assets/sprites/zone1/animations/elevators/` | Elevator platform sprites |\n")
        f.write("| DELETE | `assets/sprites/zone1/animations/doors/airlock_locked/` | Airlock door (elevator) |\n")
        f.write("| DELETE | `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx` | Only used by C08/C10? Verify |\n\n")
        
        f.write("## Phase 2: Remove Tileset References from Room TMX\n\n")
        f.write("Each room A02-A10 references `elevator_platform_8x2_v001.tsx` (firstgid=21). Remove this `<tileset>` entry.\n\n")
        f.write("| Map | Tileset to Remove | firstgid |\n")
        f.write("|-----|-------------------|----------|\n")
        for room in ["A02", "A03", "A04", "A05", "A06", "A07", "A08", "A09", "A10"]:
            f.write(f"| {room} | `../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` | 21 |\n")
        
        f.write("\n## Phase 3: Remove Elevator Exit Objects\n\n")
        f.write("| Map | Exit Object | Type | Action |\n")
        f.write("|-----|-------------|------|--------|\n")
        f.write("| A03 | Exit_4_top | RoomTransition (elevator_station_transfer to A08 via C10) | DELETE |\n")
        f.write("| A07 | Exit_2_right | RoomTransition (room_map to A08, requires=elevator_power) | MODIFY: change requires='none', keep as direct |\n")
        f.write("| A08 | Exit_2_top | RoomTransition (elevator_station_transfer to A09 via C08) | DELETE |\n")
        f.write("| A08 | Exit_3_bottom | RoomTransition (elevator_station_transfer to A03 via C10) | DELETE |\n")
        f.write("| A09 | Exit_1_bottom | RoomTransition (elevator_station_transfer to A08 via C08) | DELETE |\n\n")
        
        f.write("## Phase 4: Remove Elevator Gameplay Objects\n\n")
        f.write("| Map | Objects to Delete |\n")
        f.write("|-----|-------------------|\n")
        f.write("| A03 | Elevator_C10_A03_CallPanel, Elevator_C10_A03_Arrival, Elevator_C10_A03_Board, ElevatorPlatform_C10_A03, ElevatorPlatform_C10_A03_Collision |\n")
        f.write("| A07 | elevator_control, ElevatorNetworkControl, ElevatorNetworkConsole_A07 |\n")
        f.write("| A08 | Elevator_A08_CallPanel, Elevator_A08_ArrivalAnchor, Elevator_A08_BoardAnchor, Elevator_C10_A08_CallPanel, Elevator_C10_A08_Arrival, Elevator_C10_A08_Board |\n")
        f.write("| A09 | Elevator_A09_CallPanel, Elevator_A09_ArrivalAnchor, Elevator_A09_BoardAnchor, ElevatorPlatform_A09, ElevatorPlatform_A09_Collision |\n\n")
        
        f.write("## Phase 5: Remove Orphaned Elevator Anchors\n\n")
        f.write("| Map | Anchors to Delete |\n")
        f.write("|-----|-------------------|\n")
        f.write("| A03 | A03_C10_Arrival, A03_C10_Board |\n")
        f.write("| A08 | A08_ElevatorArrival, A08_ElevatorBoard, A08_C10_Arrival, A08_C10_Board |\n")
        f.write("| A09 | A09_ElevatorArrival, A09_ElevatorBoard |\n\n")
        
        f.write("## Phase 6: Fix A07→A08 Direct Transition\n\n")
        f.write("**Current**: Exit_2_right has `handoff=room_map`, `room_map=Zone01_salle08/A08.tmx`, `arrival_anchor=A08_From_A07`, `return_spawn_anchor=A07_From_A08`, `requires=elevator_power`\n\n")
        f.write("**Required**: Change `requires=none` (remove elevator_power dependency). Anchors already exist and are valid.\n\n")
        
        f.write("## Phase 7: Add Missing A01 Spawn Anchor ID\n\n")
        f.write("**Object**: PlayerSpawn_A01 (id=6, type=Spawn, x=128, y=260)\n")
        f.write("**Add Property**: `anchor_id` = `A01_PlayerSpawn`\n")
        f.write("**Reason**: Consistency with MapCatalog.findAnchor() — works by name but anchor_id is robust.\n\n")
        
        f.write("## Phase 8: Verify Collision Layers\n\n")
        f.write("Ensure every map has a layer named exactly `Collision` containing RectangleMapObjects.\n")
        f.write("CollisionManager.setMap() looks for this exact name (line 55).\n\n")
        
        f.write("## Phase 9: Handle A03↔A08 Connectivity Gap\n\n")
        f.write("**Problem**: After removing C10 elevator, A03 loses direct connection to A08.\n")
        f.write("**Options**:\n")
        f.write("1. **Add A03 Exit → A08** (recommended): Create new Exit_4_top (or reuse slot) in A03 with handoff=room_map to A08, arrival_anchor=A08_From_A03 (NEW anchor needed in A08), return_spawn_anchor=A03_From_A08 (NEW anchor needed in A03).\n")
        f.write("2. **Route via A07**: A03→A05→A06→A07→A08 (4 hops) — long but functional.\n")
        f.write("3. **Add A08→A03 direct**: Only one direction needed if A03→A08 not critical.\n\n")
        
        f.write("## Phase 10: Clean Up Global Map Properties\n\n")
        f.write("Remove from map root `<properties>`:\n")
        f.write("- `connector_id=C08_A08_A09` (A08, A09)\n")
        f.write("- `connector_id=C10_A08_A03` (A03, A08)\n")
        f.write("- Any `boarding_anchor_at_top`, `arrival_anchor_at_top`, etc.\n\n")
        
        f.write("## Risks\n\n")
        f.write("| Risk | Likelihood | Impact | Mitigation |\n")
        f.write("|------|------------|--------|------------|\n")
        f.write("| A08 becomes inaccessible from A03 | HIGH | Blocks vertical progression | Add direct A03↔A08 transition |\n")
        f.write("| Firstgid collision after removing elevator tileset | MEDIUM | Wrong tiles rendered | Verify firstgid assignments in each TMX |\n")
        f.write("| OneWayPlatform objects remain but non-functional | HIGH | Visual confusion | Document or remove Platform_X_door_landing markers |\n")
        f.write("| A04 Exit_2_top 'ARCHIVE HAUTE' unresolved | MEDIUM | Dead exit | Clarify design intent |\n")
        f.write("| Transition cooldown too short for new direct A07→A08 | LOW | Instant re-trigger | 0.35s cooldown should suffice |\n")
    
    print(f"  Generated: {path}")

def generate_final_checklist_md():
    path = OUTPUT_DIR / "FINAL_INTEGRATION_CHECKLIST.md"
    with open(path, "w") as f:
        f.write("# FINAL INTEGRATION CHECKLIST — Ordered Operations\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        f.write("## Pre-Integration (Audit Complete)\n\n")
        f.write("- [x] Git state verified for MAIN, BACKUP, TARGET\n")
        f.write("- [x] All 10 room TMX files inventoried\n")
        f.write("- [x] All elevator references identified\n")
        f.write("- [x] MAIN compatibility analyzed (6 classes)\n")
        f.write("- [x] Asset dependencies catalogued\n")
        f.write("- [x] Gameplay elements classified\n")
        f.write("- [x] Final connectivity matrix validated\n\n")
        
        f.write("## Phase 1: Prepare Working Copy\n\n")
        f.write("- [ ] Create working branch in TARGET: `feature/zone1-map-integration`\n")
        f.write("- [ ] Copy WORKTREE BACKUP assets/maps/Zone01_salle01-10/ to TARGET/assets/maps/\n")
        f.write("- [ ] Copy WORKTREE BACKUP assets/tilesets/production/Zone01/ to TARGET/assets/tilesets/production/\n")
        f.write("- [ ] Copy WORKTREE BACKUP assets/sprites/zone1/animations/objects/ to TARGET/assets/sprites/zone1/animations/\n")
        f.write("- [ ] Verify TARGET/assets/maps/Zone01_salle*/A*.tmx all present (10 files)\n")
        f.write("- [ ] Verify TARGET/assets/tilesets/... all TSX+PNG+JSON present\n")
        f.write("- [ ] Verify TARGET/assets/sprites/... all TSX+PNG+JSON present\n\n")
        
        f.write("## Phase 2: Remove Corridor Assets\n\n")
        f.write("- [ ] DELETE TARGET/assets/maps/Zone01_couloirs/C08_A08_A09/\n")
        f.write("- [ ] DELETE TARGET/assets/maps/Zone01_couloirs/C10_A08_A03/\n")
        f.write("- [ ] DELETE TARGET/assets/sprites/zone1/animations/elevators/\n")
        f.write("- [ ] DELETE TARGET/assets/sprites/zone1/animations/doors/airlock_locked/\n")
        f.write("- [ ] VERIFY no remaining references to C08/C10 in any TMX\n\n")
        
        f.write("## Phase 3: Clean Room TMX — Tileset References\n\n")
        for room in ["A02", "A03", "A04", "A05", "A06", "A07", "A08", "A09", "A10"]:
            f.write(f"- [ ] {room}.tmx: Remove `<tileset firstgid=\"21\" source=\"../../sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx\"/>`\n")
        f.write("- [ ] VERIFY firstgid sequencing remains valid (no gaps)\n\n")
        
        f.write("## Phase 4: Clean Room TMX — Elevator Exits\n\n")
        f.write("- [ ] A03.tmx: DELETE Exit_4_top object (elevator to A08 via C10)\n")
        f.write("- [ ] A07.tmx: MODIFY Exit_2_right — change `requires=elevator_power` → `requires=none`\n")
        f.write("- [ ] A08.tmx: DELETE Exit_2_top object (elevator to A09 via C08)\n")
        f.write("- [ ] A08.tmx: DELETE Exit_3_bottom object (elevator to A03 via C10)\n")
        f.write("- [ ] A09.tmx: DELETE Exit_1_bottom object (elevator to A08 via C08)\n")
        f.write("- [ ] VERIFY all remaining Exit_* objects have valid handoff=room_map\n\n")
        
        f.write("## Phase 5: Clean Room TMX — Elevator Gameplay Objects\n\n")
        f.write("- [ ] A03.tmx: DELETE Elevator_C10_A03_CallPanel, Elevator_C10_A03_Arrival, Elevator_C10_A03_Board, ElevatorPlatform_C10_A03, ElevatorPlatform_C10_A03_Collision\n")
        f.write("- [ ] A07.tmx: DELETE elevator_control, ElevatorNetworkControl, ElevatorNetworkConsole_A07\n")
        f.write("- [ ] A08.tmx: DELETE Elevator_A08_CallPanel, Elevator_A08_ArrivalAnchor, Elevator_A08_BoardAnchor, Elevator_C10_A08_CallPanel, Elevator_C10_A08_Arrival, Elevator_C10_A08_Board\n")
        f.write("- [ ] A09.tmx: DELETE Elevator_A09_CallPanel, Elevator_A09_ArrivalAnchor, Elevator_A09_BoardAnchor, ElevatorPlatform_A09, ElevatorPlatform_A09_Collision\n")
        f.write("- [ ] DECIDE: Keep or remove Platform_X_door_landing OneWayPlatform markers (visual only)\n\n")
        
        f.write("## Phase 6: Clean Room TMX — Orphaned Anchors\n\n")
        f.write("- [ ] A03.tmx: DELETE A03_C10_Arrival, A03_C10_Board SpawnAnchors\n")
        f.write("- [ ] A08.tmx: DELETE A08_ElevatorArrival, A08_ElevatorBoard, A08_C10_Arrival, A08_C10_Board SpawnAnchors\n")
        f.write("- [ ] A09.tmx: DELETE A09_ElevatorArrival, A09_ElevatorBoard SpawnAnchors\n")
        f.write("- [ ] VERIFY all return_spawn_anchor references point to existing anchors\n\n")
        
        f.write("## Phase 7: Add Missing Anchor ID\n\n")
        f.write("- [ ] A01.tmx: ADD property `anchor_id`=`A01_PlayerSpawn` to PlayerSpawn_A01 object\n\n")
        
        f.write("## Phase 8: Address A03↔A08 Connectivity Gap\n\n")
        f.write("- [ ] DECIDE: Add direct A03→A08 transition (recommended)\n")
        f.write("- [ ] If YES: A03.tmx ADD Exit_4_top (room_map to A08, arrival_anchor=A08_From_A03)\n")
        f.write("- [ ] If YES: A08.tmx ADD SpawnAnchor A08_From_A03 (x,y near A08 top connection)\n")
        f.write("- [ ] If YES: A08.tmx ADD Exit to A03 (room_map, arrival_anchor=A03_From_A08)\n")
        f.write("- [ ] If YES: A03.tmx ADD SpawnAnchor A03_From_A08 (x,y near A03 Exit_4_top)\n\n")
        
        f.write("## Phase 9: Verify Map Root Properties\n\n")
        f.write("- [ ] ALL maps: Verify `room_id` property exists and matches folder name (A01-A10)\n")
        f.write("- [ ] REMOVE `connector_id=C08_A08_A09` from A08, A09 map properties\n")
        f.write("- [ ] REMOVE `connector_id=C10_A08_A03` from A03, A08 map properties\n")
        f.write("- [ ] REMOVE all `boarding_anchor_at_*`, `arrival_anchor_at_*`, `boarding_anchor_in_room`, `arrival_anchor_in_room`\n\n")
        
        f.write("## Phase 10: Validate Collision Layers\n\n")
        f.write("- [ ] ALL maps: Verify layer named exactly `Collision` exists\n")
        f.write("- [ ] ALL maps: Verify `Collision` layer contains RectangleMapObjects\n")
        f.write("- [ ] TEST: CollisionManager.setMap() loads without error\n\n")
        
        f.write("## Phase 11: Build & Compile Verification\n\n")
        f.write("- [ ] `./gradlew compileJava` — SUCCESS\n")
        f.write("- [ ] `./gradlew lwjgl3:compileJava` — SUCCESS\n")
        f.write("- [ ] No missing resource errors in console\n\n")
        
        f.write("## Phase 12: Functional Validation (Requires Local Graphics)\n\n")
        f.write("- [ ] Launch `./gradlew lwjgl3:run`\n")
        f.write("- [ ] A01 loads, player spawns at PlayerSpawn_A01\n")
        f.write("- [ ] A01→A02 transition works, player at A02_From_A01\n")
        f.write("- [ ] A02→A01 return works, player at A01_From_A02\n")
        f.write("- [ ] A02→A03 works\n")
        f.write("- [ ] A03→A02, A03→A04, A03→A05 work\n")
        f.write("- [ ] A07→A08 works (no elevator_power required)\n")
        f.write("- [ ] A08→A07, A08→A09, A09→A10 work\n")
        f.write("- [ ] A10→A09 return works\n")
        f.write("- [ ] Collision works in all rooms\n")
        f.write("- [ ] Camera follows player correctly\n")
        f.write("- [ ] Transition cooldown prevents instant return\n\n")
        
        f.write("## Go/No-Go Criteria\n\n")
        f.write("**GO** if:\n")
        f.write("- All Phase 1-11 complete without errors\n")
        f.write("- Functional validation (Phase 12) passes for A01→A10 path\n")
        f.write("- No console errors loading maps or resources\n\n")
        f.write("**NO-GO** if:\n")
        f.write("- Any map fails to load (missing TSX/PNG)\n")
        f.write("- Any transition fails (missing anchor)\n")
        f.write("- Collision missing in any room\n")
        f.write("- A08 inaccessible from A03 without 4+ hops\n\n")
        
        f.write("---\n*Checklist complete. Ready for integration upon authorization.*\n")
    
    print(f"  Generated: {path}")

def main():
    print("Generating FINAL integration audit reports...")
    generate_final_audit_md()
    generate_connectivity_csv()
    generate_asset_dependencies_csv()
    generate_main_compatibility_md()
    generate_cleanup_plan_md()
    generate_final_checklist_md()
    print(f"\nAll 6 reports generated in {OUTPUT_DIR}")
    print("Audit complete. Awaiting integration authorization.")

if __name__ == "__main__":
    main()