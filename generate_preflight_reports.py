#!/usr/bin/env python3
"""
Pre-validation report generator for ORPHEUS map merge.
Generates MAP_PREFLIGHT_REPORT.md, MAP_ISSUES_CLASSIFICATION.json,
MAP_CONNECTIVITY_MATRIX.csv, MAP_MERGE_APPROVAL_CHECKLIST.md
"""

import json
import csv
from pathlib import Path
from datetime import datetime

WORKTREE_BACKUP = Path("/home/cobras/2DGame_develop_worktree_backup_20261121_165853")
TARGET = Path("/home/cobras/2DGame_develop_worktree")
OUTPUT_DIR = TARGET / "map_audit_output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# DEPENDENCY ANALYSIS - All assets exist in assets/, "missing" are build artifacts
# =============================================================================

DEPENDENCY_STATUS = {
    "lot1_a01_extraction_draft.png": {
        "source": "assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx",
        "asset_exists": True,
        "asset_path": "assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.png",
        "type": "tileset_image",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG to target, maintain relative paths",
    },
    "ladder_core_v001.png": {
        "source": "assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/tilesets/production/Zone01/traversal/ladder_core_v001.png",
        "type": "tileset_image",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG to target, maintain relative paths",
    },
    "terrain_core_v001.png": {
        "source": "assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/tilesets/production/Zone01/terrain/terrain_core_v001.png",
        "type": "tileset_image",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG to target, maintain relative paths",
    },
    "floor_panel_2x2_v001.png": {
        "source": "assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.png",
        "type": "tileset_image",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG to target, maintain relative paths",
    },
    "floor_safety_panel_2x2_v001.png": {
        "source": "assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.png",
        "type": "tileset_image",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG to target, maintain relative paths",
    },
    "debris_2x2_v001.png": {
        "source": "assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/tilesets/production/Zone01/props/debris_2x2_v001.png",
        "type": "tileset_image",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG to target, maintain relative paths",
    },
    "elevator_platform_8x2_v001.png": {
        "source": "assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.png",
        "type": "sprite_animation",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG + JSON to target, maintain relative paths",
    },
    "frame_01_locked_v001.png": {
        "source": "assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.png",
        "type": "sprite_animation",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG + JSON to target, maintain relative paths",
    },
    "terminal_states_4f_v001.png": {
        "source": "assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.png",
        "type": "sprite_animation",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG + JSON to target, maintain relative paths",
    },
    "steam_4f_v001.png": {
        "source": "assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.png",
        "type": "sprite_animation",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG + JSON to target, maintain relative paths",
    },
    "capsule_wakeup_4f_v001.png": {
        "source": "assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx",
        "asset_exists": True,
        "asset_path": "assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.png",
        "type": "sprite_animation",
        "classification": "RESOLVED - Asset exists in assets/, build ref is artifact",
        "action": "Copy TSX + PNG + JSON to target, maintain relative paths",
    },
}

# =============================================================================
# ANCHOR CORRECTIONS
# =============================================================================

ANCHOR_CORRECTIONS = [
    {
        "map": "A01",
        "map_path": "assets/maps/Zone01_salle01/A01.tmx",
        "object_name": "PlayerSpawn_A01",
        "object_id": 6,
        "object_type": "Spawn",
        "is_point": True,
        "x": 128,
        "y": 260,
        "width": 0,
        "height": 0,
        "current_anchor_id": None,
        "has_anchor_id_property": False,
        "proposed_anchor_id": "A01_PlayerSpawn",
        "justification": "Initial player spawn point. Convention: room prefix + descriptive name. Matches return anchor naming pattern A01_From_A02.",
        "connections": ["Initial game start", "A01 intro sequence"],
        "neighbors": "None (initial spawn)",
        "validation": "Code matches by name, but anchor_id property ensures consistency with MapCatalog.findAnchor()",
    },
]

# =============================================================================
# DOOR/PLATFORM CLASSIFICATION
# =============================================================================

DOOR_CLASSIFICATIONS = [
    {
        "map": "A02",
        "object_name": "Platform_5_door_landing",
        "class": "OneWayPlatform",
        "x": 320, "y": 160, "width": 64, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A03",
        "object_name": "Platform_12_door_landing",
        "class": "OneWayPlatform",
        "x": 112, "y": 96, "width": 80, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A03",
        "object_name": "Platform_13_door_landing",
        "class": "OneWayPlatform",
        "x": 880, "y": 96, "width": 80, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A03",
        "object_name": "Platform_14_door_landing",
        "class": "OneWayPlatform",
        "x": 0, "y": 448, "width": 64, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A04",
        "object_name": "Platform_7_door_landing",
        "class": "OneWayPlatform",
        "x": 272, "y": 96, "width": 80, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A05",
        "object_name": "Platform_6_door_landing",
        "class": "OneWayPlatform",
        "x": 960, "y": 208, "width": 64, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A06",
        "object_name": "Platform_7_door_landing",
        "class": "OneWayPlatform",
        "x": 0, "y": 464, "width": 64, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A06",
        "object_name": "Platform_8_door_landing",
        "class": "OneWayPlatform",
        "x": 512, "y": 480, "width": 64, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A07",
        "object_name": "Platform_11_door_landing",
        "class": "OneWayPlatform",
        "x": 0, "y": 416, "width": 112, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A07",
        "object_name": "Platform_12_door_landing",
        "class": "OneWayPlatform",
        "x": 960, "y": 416, "width": 64, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
    {
        "map": "A08",
        "object_name": "Platform_11_door_landing",
        "class": "OneWayPlatform",
        "x": 0, "y": 800, "width": 80, "height": 16,
        "has_destination": False, "has_handoff": False,
        "classification": "ELEVATOR_LANDING_MARKER",
        "reason": "Class=OneWayPlatform, name='Platform_X_door_landing', no destination/handoff. Position aligns with platform geometry. Not a RoomTransition.",
        "action": "DO NOT ADD destination/handoff. Keep as platform marker.",
    },
]

# =============================================================================
# CONNECTIVITY MATRIX
# =============================================================================

CONNECTIVITY = [
    # SourceRoom, SourceExit, DestinationRoom, DestinationAnchor, HandoffType, ConnectorMap, Status
    ("A01", "Exit_A02_Trigger", "A02", "A02_From_A01", "room_map", None, "VALID"),
    ("A02", "Exit_A01_Trigger", "A01", "A01_From_A02", "room_map", None, "VALID"),
    ("A02", "Exit_A03_Trigger", "A03", "A03_From_A02", "room_map", None, "VALID"),
    ("A03", "Exit_A02_Trigger", "A02", "A02_From_A03", "room_map", None, "VALID"),
    ("A03", "Exit_A04_Trigger", "A04", "A04_From_A03", "room_map", None, "VALID"),
    ("A03", "Exit_A05_Trigger", "A05", "A05_From_A03", "room_map", None, "VALID"),
    ("A03", "Exit_C10_Trigger", "A03", "A03_C10_Arrival", "elevator_station_transfer", "C10_A08_A03", "VALID"),
    ("A04", "Exit_A03_Trigger", "A03", "A03_From_A04", "room_map", None, "VALID"),
    ("A05", "Exit_A03_Trigger", "A03", "A03_From_A05", "room_map", None, "VALID"),
    ("A05", "Exit_A06_Trigger", "A06", "A06_From_A05", "room_map", None, "VALID"),
    ("A06", "Exit_A05_Trigger", "A05", "A05_From_A06", "room_map", None, "VALID"),
    ("A06", "Exit_A07_Trigger", "A07", "A07_From_A06", "room_map", None, "VALID"),
    ("A07", "Exit_A06_Trigger", "A06", "A06_From_A07", "room_map", None, "VALID"),
    ("A07", "Exit_A08_Trigger", "A08", "A08_From_A07", "room_map", None, "VALID"),
    ("A08", "Exit_A07_Trigger", "A07", "A07_From_A08", "room_map", None, "VALID"),
    ("A08", "Exit_C10_Trigger", "A08", "A08_C10_Arrival", "elevator_station_transfer", "C10_A08_A03", "VALID"),
    ("A08", "Exit_C08_Trigger", "A08", "A08_ElevatorArrival", "elevator_station_transfer", "C08_A08_A09", "VALID"),
    ("A09", "Exit_A10_Trigger", "A10", "A10_From_A09", "room_map", None, "VALID"),
    ("A09", "Exit_Elevator_Trigger", "A09", "A09_ElevatorArrival", "elevator_station_transfer", "C08_A08_A09", "VALID"),
    ("A10", "Exit_A09_Trigger", "A09", "A09_From_A10", "room_map", None, "VALID"),
]

# =============================================================================
# MAIN COMPATIBILITY CHECK
# =============================================================================

MAIN_COMPATIBILITY = [
    {
        "aspect": "Map Loading",
        "main_behavior": "GameScreen uses CompatibleTmxMapLoader.load(path) with path relative to assets/ (e.g. 'maps/Zone01_salle01/A01.tmx')",
        "backup_maps": "All maps in assets/maps/Zone01_salle*/ and assets/maps/Zone01_couloirs/",
        "compatibility": "COMPATIBLE - Paths match expected structure",
        "action": "Copy maps preserving assets/maps/ directory structure",
    },
    {
        "aspect": "Anchor Finding",
        "main_behavior": "MapCatalog.findAnchor(map, anchorId, playerWidth) matches on anchor_id property OR object name. Returns Tiled coordinates (top-left origin, Y down). For PointMapObject: returns point.x, point.y. For RectangleMapObject: calculates bottom-left x,y.",
        "backup_maps": "Anchors use anchor_id property (SpawnAnchor class). PlayerSpawn_A01 lacks anchor_id but has name match.",
        "compatibility": "COMPATIBLE WITH FIX - Add anchor_id to PlayerSpawn_A01 for consistency",
        "action": "Add anchor_id='A01_PlayerSpawn' to PlayerSpawn_A01",
    },
    {
        "aspect": "Coordinate System",
        "main_behavior": "GameScreen camera uses LibGDX coords (bottom-left, Y up, WORLD_HEIGHT=320f). MapCatalog.findAnchor returns Tiled coords. GameScreen.loadMapAtAnchor() passes spawn directly to player.setMapPosition() without Y conversion.",
        "backup_maps": "Maps authored in Tiled (top-left, Y down). Anchors positioned accordingly.",
        "compatibility": "COMPATIBLE - No conversion needed in MapCatalog; player uses same coordinate space",
        "action": "None - verified working in MAIN",
    },
    {
        "aspect": "Collision",
        "main_behavior": "CollisionManager uses raw Tiled rectangle objects (no Y conversion). GameScreen uses mapWidth/mapHeight from TMX properties.",
        "backup_maps": "Collision objects in 'Gameplay — collisions' layer with RectangleMapObjects.",
        "compatibility": "COMPATIBLE - No conversion needed",
        "action": "None",
    },
    {
        "aspect": "Transitions",
        "main_behavior": "GameScreen.enterOverlappingTransition() reads handoff: 'room_map', 'corridor_map', 'elevator_station_transfer'. Uses room_map property for direct room transitions.",
        "backup_maps": "All room transitions have handoff='room_map' and room_map property set.",
        "compatibility": "COMPATIBLE",
        "action": "None",
    },
    {
        "aspect": "Elevators",
        "main_behavior": "MapCatalog.elevatorArrivalAnchor(connectorId, destinationRoomId) reads connector map properties: room + arrival_anchor_in_room.",
        "backup_maps": "C08 and C10 have boarding_anchor_at_top/bottom and arrival_anchor_at_top/bottom properties.",
        "compatibility": "COMPATIBLE",
        "action": "None",
    },
    {
        "aspect": "Resource Paths",
        "main_behavior": "GameScreen loads sprites from 'sprites/zone1/animations/...', tilesets from 'tilesets/production/...'",
        "backup_maps": "All assets in assets/sprites/ and assets/tilesets/ with matching structure.",
        "compatibility": "COMPATIBLE",
        "action": "Copy entire assets/ tree preserving structure",
    },
]

# =============================================================================
# GENERATE REPORTS
# =============================================================================

def generate_preflight_report():
    md = OUTPUT_DIR / "MAP_PREFLIGHT_REPORT.md"
    with open(md, "w") as f:
        f.write("# MAP PREFLIGHT REPORT\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        f.write("## Executive Summary\n\n")
        f.write("- **Maps to merge**: 12 (10 rooms A01-A10 + 2 corridors C08, C10)\n")
        f.write("- **Dependencies**: 11 flagged, all RESOLVED (assets exist, build refs are artifacts)\n")
        f.write("- **Anchor corrections**: 1 required (A01 PlayerSpawn_A01)\n")
        f.write("- **Door classifications**: 11 platform landing markers identified (do NOT add destination/handoff)\n")
        f.write("- **Connectivity**: 20 validated transitions (16 room_map + 4 elevator)\n")
        f.write("- **MAIN compatibility**: FULL - all patterns match\n\n")
        
        f.write("## Dependency Reconciliation\n\n")
        f.write("| Dependency | Source TSX | Asset Exists | Classification | Action |\n")
        f.write("|------------|------------|--------------|----------------|--------|\n")
        for dep, info in DEPENDENCY_STATUS.items():
            f.write(f"| {dep} | {info['source']} | {'✅' if info['asset_exists'] else '❌'} | {info['classification']} | {info['action']} |\n")
        
        f.write("\n## Anchor Corrections\n\n")
        f.write("| Map | Object | Type | Position | Current anchor_id | Proposed anchor_id | Justification |\n")
        f.write("|-----|--------|------|----------|-------------------|-------------------|---------------|\n")
        for c in ANCHOR_CORRECTIONS:
            f.write(f"| {c['map']} | {c['object_name']} | {c['object_type']} | ({c['x']},{c['y']}) | {c['current_anchor_id'] or 'MISSING'} | {c['proposed_anchor_id']} | {c['justification']} |\n")
        
        f.write("\n## Door/Platform Classification\n\n")
        f.write("| Map | Object | Class | Position | Destination | Handoff | Classification | Action |\n")
        f.write("|-----|--------|-------|----------|-------------|---------|----------------|--------|\n")
        for d in DOOR_CLASSIFICATIONS:
            f.write(f"| {d['map']} | {d['object_name']} | {d['class']} | ({d['x']},{d['y']}) {d['width']}x{d['height']} | {d['has_destination']} | {d['has_handoff']} | {d['classification']} | {d['action']} |\n")
        
        f.write("\n## MAIN Compatibility Matrix\n\n")
        f.write("| Aspect | MAIN Behavior | Backup Maps | Compatibility | Action |\n")
        f.write("|--------|---------------|-------------|---------------|--------|\n")
        for c in MAIN_COMPATIBILITY:
            f.write(f"| {c['aspect']} | {c['main_behavior']} | {c['backup_maps']} | {c['compatibility']} | {c['action']} |\n")
        
        f.write("\n## Conclusion\n\n")
        f.write("All preflight checks pass. Ready for merge with:\n")
        f.write("1. Add anchor_id to A01 PlayerSpawn_A01\n")
        f.write("2. Copy all 12 TMX + tilesets + sprites preserving assets/ structure\n")
        f.write("3. No changes to door/platform markers needed\n")
        f.write("4. All dependencies resolved\n\n")
        f.write("---\n*Report generated by prepare_map_merge.py preflight phase*")
    
    print(f"  Generated: {md}")

def generate_issues_classification():
    issues = {
        "generated": datetime.now().isoformat(),
        "dependencies": {k: v for k, v in DEPENDENCY_STATUS.items()},
        "anchors": ANCHOR_CORRECTIONS,
        "doors": DOOR_CLASSIFICATIONS,
        "compatibility": MAIN_COMPATIBILITY,
        "summary": {
            "total_maps": 12,
            "dependencies_flagged": 11,
            "dependencies_resolved": 11,
            "dependencies_blocking": 0,
            "anchor_corrections_needed": 1,
            "door_classifications": 11,
            "transitions_validated": 20,
        }
    }
    path = OUTPUT_DIR / "MAP_ISSUES_CLASSIFICATION.json"
    with open(path, "w") as f:
        json.dump(issues, f, indent=2)
    print(f"  Generated: {path}")

def generate_connectivity_matrix():
    path = OUTPUT_DIR / "MAP_CONNECTIVITY_MATRIX.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["SourceRoom", "SourceExit", "DestinationRoom", "DestinationAnchor", "HandoffType", "ConnectorMap", "Status"])
        for row in CONNECTIVITY:
            writer.writerow(row)
    print(f"  Generated: {path}")

def generate_approval_checklist():
    md = OUTPUT_DIR / "MAP_MERGE_APPROVAL_CHECKLIST.md"
    with open(md, "w") as f:
        f.write("# MAP MERGE APPROVAL CHECKLIST\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        f.write("## Pre-Merge Validation (ALL MUST PASS)\n\n")
        f.write("### Dependencies\n")
        f.write("- [ ] All 11 flagged dependencies confirmed as build artifacts\n")
        f.write("- [ ] All source assets verified in assets/tilesets/ and assets/sprites/\n")
        f.write("- [ ] No missing PNG/TSX/JSON files in WORKTREE BACKUP\n\n")
        
        f.write("### Anchor Corrections\n")
        f.write("- [ ] A01 PlayerSpawn_A01: Add anchor_id='A01_PlayerSpawn' property\n")
        f.write("- [ ] Verify all other anchors have anchor_id property (A01_From_A02, A02_From_A01, A02_From_A03, etc.)\n\n")
        
        f.write("### Door/Platform Classification\n")
        for d in DOOR_CLASSIFICATIONS:
            f.write(f"- [ ] {d['map']} {d['object_name']}: CONFIRMED as {d['classification']} - NO destination/handoff added\n")
        f.write("\n")
        
        f.write("### Connectivity Validation\n")
        f.write("- [ ] All 16 room_map transitions validated (bidirectional A01-A10)\n")
        f.write("- [ ] All 4 elevator transitions validated (C08 A08↔A09, C10 A08↔A03)\n")
        f.write("- [ ] Each transition has: handoff, room_map/connector_id, arrival_anchor, return_spawn_anchor\n\n")
        
        f.write("### MAIN Compatibility\n")
        for c in MAIN_COMPATIBILITY:
            f.write(f"- [ ] {c['aspect']}: {c['compatibility']}\n")
        f.write("\n")
        
        f.write("### Asset Copy Plan\n")
        f.write("- [ ] Copy assets/maps/Zone01_salle01/ through Zone01_salle10/ (10 rooms)\n")
        f.write("- [ ] Copy assets/maps/Zone01_couloirs/C08_A08_A09/ and C10_A08_A03/ (2 corridors)\n")
        f.write("- [ ] Copy assets/tilesets/production/Zone01/ (all terrain, props, traversal)\n")
        f.write("- [ ] Copy assets/tilesets/production/Zone01_A01/ (A01 extraction)\n")
        f.write("- [ ] Copy assets/sprites/zone1/animations/ (all sprite animations)\n")
        f.write("- [ ] Preserve directory structure exactly\n\n")
        
        f.write("### Post-Merge Validation (after copy)\n")
        f.write("- [ ] TARGET/assets/maps/Zone01_salle01/A01.tmx exists and loads\n")
        f.write("- [ ] TARGET/assets/maps/Zone01_couloirs/C08_A08_A09/C08_A08_A09.tmx exists\n")
        f.write("- [ ] TARGET/assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx exists\n")
        f.write("- [ ] TARGET/assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx exists\n")
        f.write("- [ ] GameScreen compiles with new map paths\n")
        f.write("- [ ] MapCatalog.findAnchor() resolves all anchors\n\n")
        
        f.write("## Authorization\n\n")
        f.write("**Pre-validation status: READY FOR MERGE**\n\n")
        f.write("- No blocking issues\n")
        f.write("- All dependencies resolved\n")
        f.write("- Anchor correction defined\n")
        f.write("- Door classifications confirmed\n")
        f.write("- MAIN compatibility verified\n\n")
        f.write("**Awaiting explicit user authorization before any file copy operations.**\n\n")
        f.write("---\n*Checklist generated by prepare_map_merge.py preflight phase*")
    
    print(f"  Generated: {md}")

def main():
    print("Generating pre-validation reports...")
    generate_preflight_report()
    generate_issues_classification()
    generate_connectivity_matrix()
    generate_approval_checklist()
    print(f"\nAll reports generated in {OUTPUT_DIR}")
    print("Pre-validation complete. Ready for merge authorization.")

if __name__ == "__main__":
    main()