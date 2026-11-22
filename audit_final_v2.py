#!/usr/bin/env python3
"""
ORPHEUS/NÉRÉIDE-7 — Final Technical Audit v2
Complete static analysis of Zone 1 maps, anchors, connectivity, assets, and MAIN compatibility.
"""

import os
import json
import csv
import xml.etree.ElementTree as ET
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Set, Tuple, Any
from collections import defaultdict
from datetime import datetime
import shutil

# =============================================================================
# PATHS
# =============================================================================

MAIN_REPO = Path("/home/cobras/pré-msc jean-philippe perrin/2D Game/MyFirstLibGDXGame_SYNC")
WORKTREE_BACKUP = Path("/home/cobras/2DGame_develop_worktree_backup_20261121_165853")
TARGET = Path("/home/cobras/2DGame_develop_worktree")
OUTPUT_DIR = TARGET / "map_audit_output_final_v2"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

MAPS_DIR = WORKTREE_BACKUP / "assets" / "maps"

# =============================================================================
# DATA CLASSES
# =============================================================================

@dataclass
class TiledObject:
    id: int
    name: str
    type: str
    x: float
    y: float
    width: float
    height: float
    gid: Optional[int]
    properties: Dict[str, Any] = field(default_factory=dict)
    visible: bool = True
    rotation: float = 0.0
    object_class: str = ""

@dataclass
class TiledLayer:
    id: int
    name: str
    layer_type: str  # tilelayer, objectgroup, imagelayer
    visible: bool
    opacity: float
    objects: List[TiledObject] = field(default_factory=list)

@dataclass
class TilesetRef:
    firstgid: int
    source: str
    name: str = ""

@dataclass
class MapProperties:
    room_id: str = ""
    zone: str = ""
    destination: str = ""
    design_status: str = ""
    logical_size: str = ""
    tile_size: str = ""
    intro: str = ""
    notes: str = ""
    raw: Dict[str, str] = field(default_factory=dict)

@dataclass
class RoomTransition:
    name: str
    obj_id: int
    x: float
    y: float
    width: float
    height: float
    destination: str = ""
    handoff: str = ""
    room_map: str = ""
    arrival_anchor: str = ""
    return_spawn_anchor: str = ""
    connector_id: str = ""
    connector_map: str = ""
    requires: str = ""
    properties: Dict[str, Any] = field(default_factory=dict)

@dataclass
class SpawnAnchor:
    name: str
    obj_id: int
    x: float
    y: float
    width: float
    height: float
    anchor_id: str = ""
    facing: str = ""
    support_checked: bool = False
    support_y_px: Optional[float] = None
    source_connector: str = ""
    object_class: str = ""
    properties: Dict[str, Any] = field(default_factory=dict)

@dataclass
class MapAudit:
    map_name: str
    file_path: Path
    rel_path: str
    width: int
    height: int
    tilewidth: int
    tileheight: int
    properties: MapProperties
    tilesets: List[TilesetRef] = field(default_factory=list)
    layers: List[TiledLayer] = field(default_factory=list)
    transitions: List[RoomTransition] = field(default_factory=list)
    anchors: List[SpawnAnchor] = field(default_factory=list)
    all_objects: List[TiledObject] = field(default_factory=list)

@dataclass
class AnchorValidationResult:
    source_map: str
    source_exit: str
    arrival_anchor: str
    dest_map: str
    status: str  # EXISTE_ET_UNIQUE, ABSENTE, DUPLIQUEE, MAUVAISE_CLASSE, RETOUR_MANQUANT, POSITION_A_VERIFIER, NON_APPLICABLE
    dest_anchor_obj: Optional[SpawnAnchor] = None
    return_anchor: str = ""
    return_anchor_exists: bool = False
    reverse_transition_exists: bool = False
    notes: str = ""

@dataclass
class AssetDependency:
    dep_type: str
    source_map: str
    tsx_path: str
    image_path: str
    exists: bool
    shared: bool
    elevator_specific: bool
    recommendation: str
    notes: str = ""

# =============================================================================
# TMX PARSER
# =============================================================================

def parse_tmx(filepath: Path) -> Optional[MapAudit]:
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
    except ET.ParseError as e:
        print(f"  ERROR parsing {filepath}: {e}")
        return None

    audit = MapAudit(
        map_name=filepath.stem,
        file_path=filepath,
        rel_path=str(filepath.relative_to(WORKTREE_BACKUP)),
        width=int(root.get("width", 0)),
        height=int(root.get("height", 0)),
        tilewidth=int(root.get("tilewidth", 0)),
        tileheight=int(root.get("tileheight", 0)),
        properties=MapProperties(),
    )

    # Map properties
    props_elem = root.find("properties")
    if props_elem is not None:
        for prop in props_elem.findall("property"):
            name = prop.get("name", "")
            value = prop.get("value", "")
            audit.properties.raw[name] = value
            if hasattr(audit.properties, name):
                setattr(audit.properties, name, value)

    # Tilesets
    for ts in root.findall("tileset"):
        firstgid = int(ts.get("firstgid", 0))
        source = ts.get("source", "")
        name = ts.get("name", "")
        audit.tilesets.append(TilesetRef(firstgid=firstgid, source=source, name=name))

    # Layers and objects
    for layer_elem in root.findall("layer"):
        layer = TiledLayer(
            id=int(layer_elem.get("id", 0)),
            name=layer_elem.get("name", ""),
            layer_type="tilelayer",
            visible=layer_elem.get("visible", "1") == "1",
            opacity=float(layer_elem.get("opacity", 1.0)),
        )
        audit.layers.append(layer)

    for og in root.findall("objectgroup"):
        layer = TiledLayer(
            id=int(og.get("id", 0)),
            name=og.get("name", ""),
            layer_type="objectgroup",
            visible=og.get("visible", "1") == "1",
            opacity=float(og.get("opacity", 1.0)),
        )
        for obj_elem in og.findall("object"):
            obj = TiledObject(
                id=int(obj_elem.get("id", 0)),
                name=obj_elem.get("name", ""),
                type=obj_elem.get("type", ""),
                x=float(obj_elem.get("x", 0)),
                y=float(obj_elem.get("y", 0)),
                width=float(obj_elem.get("width", 0)),
                height=float(obj_elem.get("height", 0)),
                gid=int(obj_elem.get("gid", 0)) if obj_elem.get("gid") else None,
                visible=obj_elem.get("visible", "1") == "1",
                rotation=float(obj_elem.get("rotation", 0)),
                object_class=obj_elem.get("class", ""),
            )
            props = obj_elem.find("properties")
            if props is not None:
                for prop in props.findall("property"):
                    obj.properties[prop.get("name", "")] = prop.get("value", "")
            if obj.object_class:
                obj.properties["class"] = obj.object_class
            layer.objects.append(obj)
            audit.all_objects.append(obj)

            # Classify objects
            obj_type = (obj.type or obj.object_class or "").lower()
            obj_name = obj.name.lower()

            if obj_type in ("roomtransition", "room_transition") or obj_name.startswith("exit"):
                trans = RoomTransition(
                    name=obj.name,
                    obj_id=obj.id,
                    x=obj.x,
                    y=obj.y,
                    width=obj.width,
                    height=obj.height,
                    destination=obj.properties.get("destination", ""),
                    handoff=obj.properties.get("handoff", ""),
                    room_map=obj.properties.get("room_map", ""),
                    arrival_anchor=obj.properties.get("arrival_anchor", ""),
                    return_spawn_anchor=obj.properties.get("return_spawn_anchor", ""),
                    connector_id=obj.properties.get("connector_id", ""),
                    connector_map=obj.properties.get("connector_map", ""),
                    requires=obj.properties.get("requires", ""),
                    properties=obj.properties.copy(),
                )
                audit.transitions.append(trans)

            if obj_type in ("spawnanchor", "spawn_anchor") or "anchor" in obj_name or "spawn" in obj_name:
                anchor = SpawnAnchor(
                    name=obj.name,
                    obj_id=obj.id,
                    x=obj.x,
                    y=obj.y,
                    width=obj.width,
                    height=obj.height,
                    anchor_id=obj.properties.get("anchor_id", ""),
                    facing=obj.properties.get("facing", ""),
                    support_checked=obj.properties.get("support_checked", "false").lower() == "true",
                    support_y_px=float(obj.properties["support_y_px"]) if "support_y_px" in obj.properties else None,
                    source_connector=obj.properties.get("source_connector", ""),
                    object_class=obj.object_class,
                    properties=obj.properties.copy(),
                )
                audit.anchors.append(anchor)

        audit.layers.append(layer)

    return audit


def load_all_maps() -> Dict[str, MapAudit]:
    """Load all TMX maps from WORKTREE BACKUP."""
    maps = {}
    
    # Room maps
    for i in range(1, 11):
        room_dir = MAPS_DIR / f"Zone01_salle{i:02d}"
        tmx_file = room_dir / f"A{i:02d}.tmx"
        if tmx_file.exists():
            audit = parse_tmx(tmx_file)
            if audit:
                maps[audit.map_name] = audit
                print(f"  Loaded {audit.map_name}: {len(audit.transitions)} transitions, {len(audit.anchors)} anchors")
    
    # Corridor maps
    for corridor in ["C08_A08_A09", "C10_A08_A03"]:
        tmx_file = MAPS_DIR / "Zone01_couloirs" / corridor / f"{corridor}.tmx"
        if tmx_file.exists():
            audit = parse_tmx(tmx_file)
            if audit:
                maps[audit.map_name] = audit
                print(f"  Loaded {audit.map_name}: {len(audit.transitions)} transitions, {len(audit.anchors)} anchors")
    
    return maps


# =============================================================================
# ANCHOR VALIDATION
# =============================================================================

def validate_anchors(maps: Dict[str, MapAudit]) -> List[AnchorValidationResult]:
    """Validate every anchor reference by actually opening destination maps."""
    results = []
    
    # Build anchor lookup: map_name -> {anchor_id/name: SpawnAnchor}
    anchor_index = {}
    for map_name, audit in maps.items():
        anchor_index[map_name] = {}
        for anchor in audit.anchors:
            key = anchor.anchor_id or anchor.name
            if key not in anchor_index[map_name]:
                anchor_index[map_name][key] = []
            anchor_index[map_name][key].append(anchor)
    
    for map_name, audit in maps.items():
        for trans in audit.transitions:
            if not trans.arrival_anchor:
                results.append(AnchorValidationResult(
                    source_map=map_name,
                    source_exit=trans.name,
                    arrival_anchor="(empty)",
                    dest_map=trans.destination or "unknown",
                    status="NON_APPLICABLE",
                    notes="No arrival_anchor specified"
                ))
                continue
            
            dest_map_name = trans.destination
            if not dest_map_name:
                results.append(AnchorValidationResult(
                    source_map=map_name,
                    source_exit=trans.name,
                    arrival_anchor=trans.arrival_anchor,
                    dest_map="unknown",
                    status="ABSENTE",
                    notes="No destination specified"
                ))
                continue
            
            # Check destination map exists
            if dest_map_name not in maps:
                results.append(AnchorValidationResult(
                    source_map=map_name,
                    source_exit=trans.name,
                    arrival_anchor=trans.arrival_anchor,
                    dest_map=dest_map_name,
                    status="ABSENTE",
                    notes=f"Destination map {dest_map_name} not found in loaded maps"
                ))
                continue
            
            dest_audit = maps[dest_map_name]
            
            # Look up arrival anchor
            anchor_key = trans.arrival_anchor
            matching_anchors = anchor_index.get(dest_map_name, {}).get(anchor_key, [])
            
            if not matching_anchors:
                results.append(AnchorValidationResult(
                    source_map=map_name,
                    source_exit=trans.name,
                    arrival_anchor=trans.arrival_anchor,
                    dest_map=dest_map_name,
                    status="ABSENTE",
                    notes=f"Anchor '{anchor_key}' not found in {dest_map_name}"
                ))
                continue
            
            if len(matching_anchors) > 1:
                results.append(AnchorValidationResult(
                    source_map=map_name,
                    source_exit=trans.name,
                    arrival_anchor=trans.arrival_anchor,
                    dest_map=dest_map_name,
                    status="DUPLIQUEE",
                    dest_anchor_obj=matching_anchors[0],
                    notes=f"Anchor '{anchor_key}' appears {len(matching_anchors)} times in {dest_map_name}"
                ))
                continue
            
            dest_anchor = matching_anchors[0]
            
            # Check anchor class
            class_ok = dest_anchor.object_class in ("SpawnAnchor", "") or "anchor" in dest_anchor.name.lower()
            class_status = "EXISTE_ET_UNIQUE" if class_ok else "MAUVAISE_CLASSE"
            
            # Check return anchor
            return_anchor = trans.return_spawn_anchor
            return_exists = False
            if return_anchor:
                return_matches = anchor_index.get(map_name, {}).get(return_anchor, [])
                return_exists = len(return_matches) > 0
            
            # Check reverse transition
            reverse_exists = False
            if return_anchor:
                for rev_trans in dest_audit.transitions:
                    if rev_trans.destination == map_name and rev_trans.arrival_anchor == return_anchor:
                        reverse_exists = True
                        break
            
            status = class_status
            if not return_exists:
                status = "RETOUR_MANQUANT"
            elif not reverse_exists:
                status = "POSITION_A_VERIFIER"  # Return anchor exists but no reverse transition
            
            results.append(AnchorValidationResult(
                source_map=map_name,
                source_exit=trans.name,
                arrival_anchor=trans.arrival_anchor,
                dest_map=dest_map_name,
                status=status,
                dest_anchor_obj=dest_anchor,
                return_anchor=return_anchor,
                return_anchor_exists=return_exists,
                reverse_transition_exists=reverse_exists,
                notes=f"Anchor class: {dest_anchor.object_class or 'none'}, facing: {dest_anchor.facing}, support_y_px: {dest_anchor.support_y_px}"
            ))
    
    return results


# =============================================================================
# CONNECTIVITY ANALYSIS
# =============================================================================

def build_connectivity_graph(maps: Dict[str, MapAudit], exclude_elevators: bool = False) -> Dict:
    """Build directed graph of room connections."""
    graph = defaultdict(list)
    reverse_graph = defaultdict(list)
    
    for map_name, audit in maps.items():
        for trans in audit.transitions:
            if exclude_elevators and trans.handoff in ("elevator_station_transfer", "corridor_map", "use_existing_elevator_transfer"):
                continue
            if exclude_elevators and trans.connector_id in ("C08_A08_A09", "C10_A08_A03"):
                continue
            
            if trans.destination:
                graph[map_name].append({
                    "exit": trans.name,
                    "dest": trans.destination,
                    "arrival_anchor": trans.arrival_anchor,
                    "return_anchor": trans.return_spawn_anchor,
                    "handoff": trans.handoff,
                    "requires": trans.requires,
                })
                reverse_graph[trans.destination].append(map_name)
    
    return {"forward": dict(graph), "reverse": dict(reverse_graph)}


def analyze_reachability(graph: Dict, start: str = "A01") -> Dict:
    """Find all reachable rooms from start."""
    forward = graph.get("forward", {})
    visited = set()
    queue = [start]
    
    while queue:
        current = queue.pop(0)
        if current in visited:
            continue
        visited.add(current)
        for conn in forward.get(current, []):
            if conn["dest"] not in visited:
                queue.append(conn["dest"])
    
    all_rooms = {k for k in forward.keys()} | {v["dest"] for conns in forward.values() for v in conns}
    unreachable = all_rooms - visited
    
    return {
        "reachable": sorted(visited),
        "unreachable": sorted(unreachable),
        "start": start,
    }


def find_isolated_groups(graph: Dict) -> List[List[str]]:
    """Find connected components."""
    forward = graph.get("forward", {})
    all_nodes = set(forward.keys()) | {v["dest"] for conns in forward.values() for v in conns}
    visited = set()
    groups = []
    
    for node in all_nodes:
        if node in visited:
            continue
        component = []
        queue = [node]
        while queue:
            current = queue.pop(0)
            if current in visited:
                continue
            visited.add(current)
            component.append(current)
            for conn in forward.get(current, []):
                if conn["dest"] not in visited:
                    queue.append(conn["dest"])
            # Also check reverse
            for src, conns in forward.items():
                for c in conns:
                    if c["dest"] == current and src not in visited:
                        queue.append(src)
        groups.append(sorted(component))
    
    return groups


# =============================================================================
# ASSET DEPENDENCY AUDIT
# =============================================================================

def audit_assets(maps: Dict[str, MapAudit]) -> List[AssetDependency]:
    """Audit all tileset and sprite dependencies."""
    deps = []
    tsx_cache = {}
    
    # First, find all unique TSX references
    tsx_refs = defaultdict(set)  # tsx_path -> set of maps
    for map_name, audit in maps.items():
        for ts in audit.tilesets:
            if ts.source:
                tsx_refs[ts.source].add(map_name)
    
    # Resolve each TSX
    for tsx_rel, referencing_maps in tsx_refs.items():
        # Resolve absolute path
        # TSX paths are relative to the map file
        # We need to find a map that references it to resolve
        sample_map = next(iter(referencing_maps))
        map_dir = MAPS_DIR / sample_map[:11] / f"{sample_map}.tmx"  # approximate
        # Better: search for the TSX in the backup
        tsx_abs = None
        for root, dirs, files in os.walk(WORKTREE_BACKUP / "assets"):
            for f in files:
                if f.endswith(".tsx"):
                    full = Path(root) / f
                    rel = full.relative_to(WORKTREE_BACKUP / "assets")
                    if str(rel) == tsx_rel.replace("../", "").replace("../../", ""):
                        tsx_abs = full
                        break
            if tsx_abs:
                break
        
        if not tsx_abs:
            # Try direct path
            tsx_abs = WORKTREE_BACKUP / "assets" / tsx_rel.replace("../", "")
        
        if not tsx_abs or not tsx_abs.exists():
            # Search by filename
            tsx_name = Path(tsx_rel).name
            for root, dirs, files in os.walk(WORKTREE_BACKUP / "assets"):
                if tsx_name in files:
                    tsx_abs = Path(root) / tsx_name
                    break
        
        image_path = ""
        exists = False
        if tsx_abs and tsx_abs.exists():
            exists = True
            # Parse TSX for image
            try:
                tree = ET.parse(tsx_abs)
                root = tree.getroot()
                img = root.find("image")
                if img is not None:
                    img_src = img.get("source", "")
                    if img_src:
                        # Resolve image relative to TSX
                        img_abs = (tsx_abs.parent / img_src).resolve()
                        image_path = str(img_abs.relative_to(WORKTREE_BACKUP))
                        if not img_abs.exists():
                            exists = False
            except:
                pass
        
        # Determine if elevator-specific
        elevator_specific = any("elevator" in str(m).lower() or "airlock" in str(m).lower() for m in [tsx_rel, image_path])
        shared = len(referencing_maps) > 1
        
        if "elevator" in tsx_rel.lower() or "airlock" in tsx_rel.lower():
            recommendation = "SUPPRIMER (ascenseur)"
        elif not exists:
            recommendation = "VÉRIFIER (fichier manquant)"
        elif shared:
            recommendation = "CONSERVER (partagé)"
        else:
            recommendation = "CONSERVER (spécifique)"
        
        deps.append(AssetDependency(
            dep_type="TSX",
            source_map=", ".join(sorted(referencing_maps)),
            tsx_path=tsx_rel,
            image_path=image_path,
            exists=exists,
            shared=shared,
            elevator_specific=elevator_specific,
            recommendation=recommendation,
            notes=f"Referenced by: {', '.join(sorted(referencing_maps))}"
        ))
    
    return deps


# =============================================================================
# MAIN COMPATIBILITY AUDIT
# =============================================================================

def audit_main_compatibility() -> Dict:
    """Analyze MAIN Java code for map integration requirements."""
    findings = {}
    
    # MapCatalog
    mapcatalog_path = MAIN_REPO / "core/src/main/java/com/metroidvania/world/MapCatalog.java"
    if mapcatalog_path.exists():
        content = mapcatalog_path.read_text()
        findings["MapCatalog"] = {
            "file": str(mapcatalog_path.relative_to(MAIN_REPO)),
            "findAnchor_returns_tiled_coords": "point.getPoint().x, point.getPoint().y" in content,
            "findAnchor_handles_RectangleMapObject": "RectangleMapObject" in content,
            "findAnchor_applies_facing": "facing" in content and "playerWidth" in content,
            "findAnchor_fallback_to_name": "object.getName()" in content,
            "elevatorArrivalAnchor_reads_connector": "arrival_anchor_in_room" in content,
            "roomPath_uses_room_id": 'findMap("room_id"' in content,
            "connectorPath_uses_connector_id": 'findMap("connector_id"' in content,
        }
    
    # GameScreen
    gamescreen_path = MAIN_REPO / "core/src/main/java/com/metroidvania/screens/GameScreen.java"
    if gamescreen_path.exists():
        content = gamescreen_path.read_text()
        findings["GameScreen"] = {
            "file": str(gamescreen_path.relative_to(MAIN_REPO)),
            "map_path_format": "maps/Zone01_salle01/A01.tmx" in content,
            "exit_detection": 'startsWith("Exit")' in content,
            "transition_cooldown": "transitionCooldown = 0.35f" in content,
            "cooldown_check": "transitionCooldown == 0f" in content,
            "handoff_room_map": '"room_map".equals(handoff)' in content,
            "handoff_elevator": '"elevator_station_transfer".equals(handoff)' in content,
            "handoff_corridor": '"corridor_map".equals(handoff)' in content,
            "loadMapAtAnchor_calls_findAnchor": "MapCatalog.findAnchor" in content,
            "player_setMapPosition": "player.setMapPosition" in content,
            "requires_check": "elevator_power" in content and "securityKeyA" in content,
        }
    
    # CollisionManager
    collision_path = MAIN_REPO / "core/src/main/java/com/metroidvania/physics/CollisionManager.java"
    if collision_path.exists():
        content = collision_path.read_text()
        findings["CollisionManager"] = {
            "file": str(collision_path.relative_to(MAIN_REPO)),
            "layer_name": '"Collision"' in content,
            "y_conversion": "mapHeightPx - rectangle.y - rectangle.height" in content,
            "uses_RectangleMapObject": "RectangleMapObject" in content,
            "no_OneWayPlatform": "OneWayPlatform" not in content,
        }
    
    # CompatibleTmxMapLoader
    loader_path = MAIN_REPO / "core/src/main/java/com/metroidvania/world/CompatibleTmxMapLoader.java"
    if loader_path.exists():
        content = loader_path.read_text()
        findings["CompatibleTmxMapLoader"] = {
            "file": str(loader_path.relative_to(MAIN_REPO)),
            "tsx_relative_resolution": "getRelativeFileHandle" in content,
        }
    
    return findings


# =============================================================================
# GAMEPLAY OBJECT COMPATIBILITY
# =============================================================================

def classify_gameplay_objects(maps: Dict[str, MapAudit], main_findings: Dict) -> List[Dict]:
    """Classify all Tiled object types by MAIN support."""
    object_types = defaultdict(lambda: {"count": 0, "maps": set(), "properties": set(), "classes": set()})
    
    for map_name, audit in maps.items():
        for obj in audit.all_objects:
            key = obj.type or obj.object_class or "untyped"
            object_types[key]["count"] += 1
            object_types[key]["maps"].add(map_name)
            object_types[key]["classes"].add(obj.object_class)
            object_types[key]["properties"].update(obj.properties.keys())
    
    # MAIN support mapping
    main_support = {
        "RoomTransition": {"supported": True, "class": "GameScreen", "method": "enterOverlappingTransition"},
        "SpawnAnchor": {"supported": True, "class": "MapCatalog", "method": "findAnchor"},
        "Spawn": {"supported": True, "class": "MapCatalog", "method": "findAnchor (fallback to name)"},
        "Collision": {"supported": True, "class": "CollisionManager", "method": "loadCollisions (layer 'Collision')"},
        "OneWayPlatform": {"supported": False, "class": "None", "method": "Not handled by CollisionManager"},
        "OneWayMovingPlatform": {"supported": False, "class": "None", "method": "Not in MAIN"},
        "ElevatorStation": {"supported": False, "class": "None", "method": "Only 'activate_elevator_network' in GameScreen"},
        "ElevatorPlatform": {"supported": False, "class": "None", "method": "Not in MAIN"},
        "InteractiveTerminal": {"supported": True, "class": "GameScreen", "method": "activateNearbyTerminals (archive_terminal)"},
        "AnimatedProps": {"supported": True, "class": "GameScreen", "method": "drawAnimatedProps (rendered manually)"},
        "Collectible": {"supported": True, "class": "GameScreen", "method": "collectOverlappingItems (action=collect_security_key_a)"},
        "AbilityGate": {"supported": True, "class": "GameScreen", "method": "enterOverlappingTransition (requires check)"},
        "Enemy": {"supported": False, "class": "None", "method": "Not in current MAIN"},
        "Hazard": {"supported": False, "class": "None", "method": "Not in MAIN"},
        "Ladder": {"supported": False, "class": "None", "method": "Not in MAIN (tileset exists but no code)"},
    }
    
    results = []
    for obj_type, info in sorted(object_types.items()):
        support = main_support.get(obj_type, {"supported": False, "class": "Unknown", "method": "Unknown"})
        results.append({
            "object_type": obj_type,
            "count": info["count"],
            "maps": sorted(info["maps"]),
            "classes": sorted(info["classes"]),
            "properties": sorted(info["properties"]),
            "main_supported": support["supported"],
            "main_class": support["class"],
            "main_method": support["method"],
            "verdict": "FUNCTIONAL" if support["supported"] else ("VISUAL_ONLY" if obj_type in ("OneWayPlatform", "AnimatedProps") else "NOT_SUPPORTED"),
        })
    
    return results


# =============================================================================
# COORDINATE AUDIT
# =============================================================================

def audit_coordinates(main_findings: Dict) -> Dict:
    """Analyze coordinate system handling from MAIN code."""
    return {
        "tiled_coordinate_system": {
            "origin": "top-left",
            "y_direction": "DOWN",
            "units": "pixels",
            "evidence": "Tiled standard; MapCatalog.findAnchor returns point.getPoint().x, point.getPoint().y directly"
        },
        "libgdx_coordinate_system": {
            "origin": "bottom-left",
            "y_direction": "UP",
            "units": "pixels",
            "evidence": "GameScreen uses OrthographicCamera with Y up; WORLD_HEIGHT=320f"
        },
        "mapcatalog_findanchor": {
            "returns": "Tiled coordinates (Y down)",
            "point_object": "returns point.x, point.y directly",
            "rectangle_object": "returns rectangle.x + (width-playerWidth)/2, rectangle.y (bottom edge in Tiled)",
            "facing_offset": "applies playerWidth offset based on facing direction",
            "fallback": "uses object.getName() if no anchor_id match",
            "evidence": "MapCatalog.java:79-95"
        },
        "collisionmanager": {
            "converts_y": True,
            "formula": "rectangle.y = mapHeightPx - rectangle.y - rectangle.height",
            "evidence": "CollisionManager.java:42-44"
        },
        "gamescreen_loadmapatanchor": {
            "calls_findanchor": True,
            "passes_spawn_directly": "player.setMapPosition(spawn[0], spawn[1])",
            "no_y_conversion": True,
            "evidence": "GameScreen.java:291-307"
        },
        "critical_finding": "MapCatalog.findAnchor() returns TILED coordinates (Y down). GameScreen passes these directly to player.setMapPosition() which expects LIBGDX coordinates (Y up). This works only if anchor Y values in Tiled happen to match desired LibGDX Y positions. CollisionManager converts Y at load time. No conversion in MapCatalog.",
        "support_y_px": {
            "used_in_main": False,
            "evidence": "Not referenced in MapCatalog, GameScreen, or CollisionManager"
        },
        "facing": {
            "used_in_main": True,
            "evidence": "MapCatalog.findAnchor applies facing offset (left/right/up/down) using playerWidth"
        },
        "transition_cooldown": {
            "value": "0.35f seconds",
            "purpose": "Prevents immediate re-trigger of transition after map change",
            "evidence": "GameScreen.java:130, 310"
        },
    }


# =============================================================================
# REPORT GENERATORS
# =============================================================================

def generate_network_analysis(maps: Dict[str, MapAudit], anchor_results: List[AnchorValidationResult], 
                               reachability: Dict, isolated_groups: List[List[str]],
                               archiv_haute_info: Dict):
    path = OUTPUT_DIR / "FINAL_NETWORK_ANALYSIS.md"
    with open(path, "w") as f:
        f.write("# FINAL NETWORK ANALYSIS\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        
        # Current graph
        f.write("## Current Connectivity Graph (All Transitions)\n\n")
        f.write("```\n")
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            if audit.transitions:
                f.write(f"{map_name}:\n")
                for t in audit.transitions:
                    elevator_mark = " [ELEVATOR]" if t.handoff in ("elevator_station_transfer", "corridor_map", "use_existing_elevator_transfer") else ""
                    f.write(f"  {t.name} -> {t.destination} ({t.handoff or 'none'}) anchor={t.arrival_anchor}{elevator_mark}\n")
        f.write("```\n\n")
        
        # Graph after elevator removal
        graph_no_elev = build_connectivity_graph(maps, exclude_elevators=True)
        f.write("## Connectivity Graph (Excluding C08/C10 Elevators)\n\n")
        f.write("```\n")
        for src in sorted(graph_no_elev["forward"].keys()):
            f.write(f"{src}:\n")
            for c in graph_no_elev["forward"][src]:
                f.write(f"  {c['exit']} -> {c['dest']} ({c['handoff']}) anchor={c['arrival_anchor']} requires={c['requires']}\n")
        f.write("```\n\n")
        
        # Reachability
        f.write("## Reachability from A01 (No Elevators)\n\n")
        f.write(f"**Reachable**: {', '.join(reachability['reachable'])}\n")
        f.write(f"**Unreachable**: {', '.join(reachability['unreachable']) if reachability['unreachable'] else 'None'}\n\n")
        
        # Isolated groups
        f.write("## Isolated Groups (No Elevators)\n\n")
        for i, group in enumerate(isolated_groups):
            f.write(f"Group {i+1}: {', '.join(group)}\n")
        f.write("\n")
        
        # Archive Haute
        f.write("## A04 ARCHIVE HAUTE Analysis\n\n")
        for k, v in archiv_haute_info.items():
            f.write(f"- **{k}**: {v}\n")
        f.write("\n")
        
        # Required direct connections
        f.write("## Required Direct Connections (Post-Elevator Removal)\n\n")
        f.write("| Source | Destination | Reason | Status |\n")
        f.write("|--------|-------------|--------|--------|\n")
        f.write("| A03 | A08 | Was via C10 elevator | À_CRÉER (optionnel, parcours via A05-A06-A07 existe) |\n")
        f.write("| A08 | A09 | Was via C08 elevator | À_CRÉER (requis pour continuité) |\n")
        f.write("| A04 | ARCHIVE HAUTE | Destination inconnue | À_CLARIFIER |\n")
        f.write("\n")
        
        # Anchor validation summary
        f.write("## Anchor Validation Summary\n\n")
        status_counts = defaultdict(int)
        for r in anchor_results:
            status_counts[r.status] += 1
        for status, count in sorted(status_counts.items()):
            f.write(f"- {status}: {count}\n")
        f.write("\n")
        
        # Detailed anchor issues
        f.write("## Anchor Issues Detail\n\n")
        f.write("| Source | Exit | Arrival Anchor | Dest | Status | Notes |\n")
        f.write("|--------|------|----------------|------|--------|-------|\n")
        for r in anchor_results:
            if r.status != "EXISTE_ET_UNIQUE":
                f.write(f"| {r.source_map} | {r.source_exit} | {r.arrival_anchor} | {r.dest_map} | {r.status} | {r.notes} |\n")
    
    print(f"  Generated: {path}")


def generate_connectivity_csv(maps: Dict[str, MapAudit], anchor_results: List[AnchorValidationResult]):
    path = OUTPUT_DIR / "FINAL_CONNECTIVITY_MATRIX.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "SourceRoom", "SourceExit", "DestinationRoom", "DestinationAnchor",
            "ReturnAnchor", "Handoff", "RoomMap", "Requires",
            "SourceExists", "DestinationExists", "ArrivalAnchorExists",
            "ReturnAnchorExists", "ReverseConnectionExists",
            "StaticStatus", "Notes"
        ])
        
        anchor_lookup = {(r.source_map, r.source_exit): r for r in anchor_results}
        
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for t in audit.transitions:
                ar = anchor_lookup.get((map_name, t.name))
                writer.writerow([
                    map_name, t.name, t.destination, t.arrival_anchor,
                    t.return_spawn_anchor, t.handoff, t.room_map, t.requires,
                    "YES", "YES" if t.destination in maps else "NO",
                    "YES" if ar and ar.status == "EXISTE_ET_UNIQUE" else "NO",
                    "YES" if ar and ar.return_anchor_exists else "NO",
                    "YES" if ar and ar.reverse_transition_exists else "NO",
                    ar.status if ar else "NO_VALIDATION",
                    ar.notes if ar else ""
                ])
    print(f"  Generated: {path}")


def generate_anchor_validation_report(anchor_results: List[AnchorValidationResult], maps: Dict[str, MapAudit]):
    path = OUTPUT_DIR / "ANCHOR_VALIDATION_REPORT.md"
    with open(path, "w") as f:
        f.write("# ANCHOR VALIDATION REPORT\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        
        # Summary
        f.write("## Summary\n\n")
        status_counts = defaultdict(int)
        for r in anchor_results:
            status_counts[r.status] += 1
        for status, count in sorted(status_counts.items()):
            f.write(f"- {status}: {count}\n")
        f.write("\n")
        
        # Complete inventory
        f.write("## Complete Anchor Inventory\n\n")
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            if audit.anchors:
                f.write(f"### {map_name}\n\n")
                f.write("| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |\n")
                f.write("|------|-----------|-------|----------|--------|--------------|-----------------|\n")
                for a in audit.anchors:
                    f.write(f"| {a.name} | {a.anchor_id or '(none)'} | {a.object_class or '(none)'} | ({a.x:.0f},{a.y:.0f}) {a.width:.0f}x{a.height:.0f} | {a.facing or '-'} | {a.support_y_px or '-'} | {a.support_checked} |\n")
                f.write("\n")
        
        # Issues by type
        f.write("## Issues by Type\n\n")
        
        f.write("### ABSENTE (Missing Anchors)\n\n")
        for r in anchor_results:
            if r.status == "ABSENTE":
                f.write(f"- **{r.source_map}.{r.source_exit}** -> {r.dest_map}: `{r.arrival_anchor}` not found\n")
        
        f.write("\n### DUPLIQUEE (Duplicate Anchors)\n\n")
        for r in anchor_results:
            if r.status == "DUPLIQUEE":
                f.write(f"- **{r.dest_map}**: `{r.arrival_anchor}` appears multiple times\n")
        
        f.write("\n### MAUVAISE_CLASSE (Wrong Class)\n\n")
        for r in anchor_results:
            if r.status == "MAUVAISE_CLASSE":
                f.write(f"- **{r.dest_map}.{r.arrival_anchor}**: class={r.dest_anchor_obj.object_class if r.dest_anchor_obj else 'unknown'}\n")
        
        f.write("\n### RETOUR_MANQUANT (Missing Return Anchor)\n\n")
        for r in anchor_results:
            if r.status == "RETOUR_MANQUANT":
                f.write(f"- **{r.source_map}.{r.source_exit}**: return_anchor=`{r.return_anchor}` not found in {r.source_map}\n")
        
        f.write("\n### POSITION_A_VERIFIER (Return Anchor Exists But No Reverse Transition)\n\n")
        for r in anchor_results:
            if r.status == "POSITION_A_VERIFIER":
                f.write(f"- **{r.source_map}** <-> **{r.dest_map}**: Return anchor exists but no reverse transition defined\n")
        
        f.write("\n### PlayerSpawn_A01 Special Check\n\n")
        a01 = maps.get("A01")
        if a01:
            for a in a01.anchors:
                if "PlayerSpawn" in a.name:
                    f.write(f"- **Object**: {a.name}\n")
                    f.write(f"- **anchor_id**: {a.anchor_id or 'MISSING'}\n")
                    f.write(f"- **Position**: ({a.x}, {a.y})\n")
                    f.write(f"- **Class**: {a.object_class or '(none)'}\n")
                    f.write(f"- **ISSUE**: Missing anchor_id property — MapCatalog.findAnchor() falls back to name match but anchor_id is more robust\n")
    
    print(f"  Generated: {path}")


def generate_coordinate_audit(coord_audit: Dict, main_findings: Dict):
    path = OUTPUT_DIR / "MAIN_COORDINATE_AND_TRANSITION_AUDIT.md"
    with open(path, "w") as f:
        f.write("# MAIN COORDINATE AND TRANSITION AUDIT\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        
        f.write("## Coordinate System Analysis\n\n")
        for section, data in coord_audit.items():
            f.write(f"### {section.replace('_', ' ').title()}\n\n")
            if isinstance(data, dict):
                for k, v in data.items():
                    f.write(f"- **{k}**: {v}\n")
            else:
                f.write(f"{data}\n")
            f.write("\n")
        
        f.write("## Transition Flow Analysis\n\n")
        f.write("### GameScreen.enterOverlappingTransition()\n\n")
        f.write("1. Iterates all map objects\n")
        f.write("2. Filters: name.startsWith(\"Exit\") AND destination != null AND overlapsPlayer()\n")
        f.write("3. Checks requires: elevator_power, securityKeyA\n")
        f.write("4. Reads handoff property:\n")
        f.write("   - `room_map`: uses room_map property directly\n")
        f.write("   - `elevator_station_transfer`: resolves via MapCatalog.elevatorArrivalAnchor()\n")
        f.write("   - `corridor_map`: uses connector_id to find corridor map\n")
        f.write("5. Calls loadMapAtAnchor(destinationPath, arrivalAnchor)\n\n")
        
        f.write("### GameScreen.loadMapAtAnchor()\n\n")
        f.write("1. Loads new map via CompatibleTmxMapLoader\n")
        f.write("2. Calls MapCatalog.findAnchor(nextMap, anchorId, PLAYER_SIZE)\n")
        f.write("3. If anchor not found: ERROR, disposes new map, returns\n")
        f.write("4. Disposes old map and renderer\n")
        f.write("5. Sets new map, updates dimensions and layer groups\n")
        f.write("6. **player.setMapPosition(clamp(spawn[0], 0, mapWidth-PLAYER_SIZE), spawn[1])**\n")
        f.write("7. Sets transitionCooldown = 0.35f\n")
        f.write("8. Sets waitingForMovementRelease = true\n\n")
        
        f.write("## Bug de Retour Immédiat - Analysis\n\n")
        f.write("### Possible Causes\n\n")
        f.write("| Cause | Evidence | Verifiable Statically |\n")
        f.write("|-------|----------|----------------------|\n")
        f.write("| Arrival anchor inside Exit trigger zone of new room | Anchor position overlaps Exit rectangle in destination map | YES - check anchor (x,y) vs Exit rectangles |\n")
        f.write("| Return anchor inside Exit trigger zone of source room | return_spawn_anchor position overlaps Exit rectangle | YES - check return anchor vs Exit rectangles |\n")
        f.write("| transitionCooldown too short | 0.35s may be insufficient for player to move clear | REQUIRES FUNCTIONAL TEST |\n")
        f.write("| Player facing direction places them in trigger | MapCatalog.findAnchor applies facing offset | YES - check facing property |\n")
        f.write("| support_y_px not respected | Not used in MAIN code | YES - property exists but unused |\n")
        f.write("| Collision not loaded before position check | CollisionManager.setMap() called after player position | YES - order in loadMapAtAnchor() |\n\n")
        
        f.write("### Test Procedure for Each Connection\n\n")
        f.write("1. Launch game, reach source room\n")
        f.write("2. Approach Exit trigger\n")
        f.write("3. Verify transition triggers\n")
        f.write("4. Verify player appears at arrival_anchor in destination\n")
        f.write("5. Verify player does NOT immediately transition back\n")
        f.write("6. Verify player can move freely in destination\n")
        f.write("7. Approach return Exit\n")
        f.write("8. Verify return transition works\n")
        f.write("9. Verify player appears at return_spawn_anchor\n")
        f.write("10. Repeat 3x for reliability\n\n")
        
        f.write("## MAIN Code References\n\n")
        for class_name, info in main_findings.items():
            f.write(f"### {class_name}\n\n")
            f.write(f"**File**: `{info['file']}`\n\n")
            for k, v in info.items():
                if k != 'file':
                    f.write(f"- {k}: {v}\n")
            f.write("\n")
    
    print(f"  Generated: {path}")


def generate_asset_dependencies_csv(asset_deps: List[AssetDependency]):
    path = OUTPUT_DIR / "COMPLETE_ASSET_DEPENDENCIES.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Type", "SourceMap", "TSXPath", "ReferencedResource", "Exists",
            "SharedResource", "ElevatorSpecific", "Recommendation", "Notes"
        ])
        for d in asset_deps:
            writer.writerow([
                d.dep_type, d.source_map, d.tsx_path, d.image_path,
                "YES" if d.exists else "NO", "YES" if d.shared else "NO",
                "YES" if d.elevator_specific else "NO", d.recommendation, d.notes
            ])
    print(f"  Generated: {path}")


def generate_gameplay_compatibility(gameplay_objects: List[Dict]):
    path = OUTPUT_DIR / "GAMEPLAY_OBJECT_COMPATIBILITY.md"
    with open(path, "w") as f:
        f.write("# GAMEPLAY OBJECT COMPATIBILITY\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        
        f.write("## Object Classification\n\n")
        f.write("| Object Type | Count | Maps | Tiled Classes | Properties | MAIN Supported | MAIN Class | MAIN Method | Verdict |\n")
        f.write("|-------------|-------|------|---------------|------------|----------------|------------|-------------|---------|\n")
        for obj in gameplay_objects:
            f.write(f"| {obj['object_type']} | {obj['count']} | {', '.join(obj['maps'])} | {', '.join(obj['classes'])} | {', '.join(obj['properties'][:10])} | {'YES' if obj['main_supported'] else 'NO'} | {obj['main_class']} | {obj['main_method']} | {obj['verdict']} |\n")
        
        f.write("\n## Detailed Analysis\n\n")
        
        f.write("### Fully Functional (MAIN Supported)\n\n")
        for obj in gameplay_objects:
            if obj['main_supported']:
                f.write(f"#### {obj['object_type']}\n\n")
                f.write(f"- **Maps**: {', '.join(obj['maps'])}\n")
                f.write(f"- **Tiled Class**: {', '.join(obj['classes'])}\n")
                f.write(f"- **Properties Used**: {', '.join(obj['properties'])}\n")
                f.write(f"- **MAIN Handler**: {obj['main_class']}.{obj['main_method']}\n")
                f.write(f"- **Behavior**: Fully implemented in MAIN\n\n")
        
        f.write("### Visual Only (Rendered But No Gameplay Logic)\n\n")
        for obj in gameplay_objects:
            if obj['verdict'] == 'VISUAL_ONLY':
                f.write(f"#### {obj['object_type']}\n\n")
                f.write(f"- **Maps**: {', '.join(obj['maps'])}\n")
                f.write(f"- **Note**: Rendered by GameMapRenderer (tile objects) or GameScreen.drawAnimatedProps() but no collision/interaction logic\n\n")
        
        f.write("### Not Supported (No MAIN Code)\n\n")
        for obj in gameplay_objects:
            if obj['verdict'] == 'NOT_SUPPORTED':
                f.write(f"#### {obj['object_type']}\n\n")
                f.write(f"- **Maps**: {', '.join(obj['maps'])}\n")
                f.write(f"- **Note**: Objects exist in TMX but MAIN has no handling code\n")
                f.write(f"- **Action**: Will be inert in game. Remove or implement support.\n\n")
    
    print(f"  Generated: {path}")


def generate_elevator_cleanup_plan(maps: Dict[str, MapAudit], asset_deps: List[AssetDependency]):
    path = OUTPUT_DIR / "ELEVATOR_CLEANUP_PLAN.md"
    with open(path, "w") as f:
        f.write("# ELEVATOR CLEANUP PLAN\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        
        f.write("## Elements to NEUTRALIZE (Keep in TMX but Disable)\n\n")
        f.write("| Map | Object | Type | Action |\n")
        f.write("|-----|--------|------|--------|\n")
        
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for t in audit.transitions:
                if t.handoff in ("elevator_station_transfer", "corridor_map", "use_existing_elevator_transfer") or \
                   t.connector_id in ("C08_A08_A09", "C10_A08_A03"):
                    f.write(f"| {map_name} | {t.name} | RoomTransition | Change handoff to 'room_map', remove connector_id, set requires='none' |\n")
            
            for obj in audit.all_objects:
                if obj.object_class in ("ElevatorStation", "ElevatorPlatform", "OneWayMovingPlatform") or \
                   "Elevator" in obj.name or "elevator" in obj.name.lower():
                    f.write(f"| {map_name} | {obj.name} | {obj.object_class or obj.type} | Neutralize (set visible=false, remove properties) |\n")
        
        f.write("\n## Elements to REMOVE (Delete from TMX)\n\n")
        f.write("| Map | Object | Reason |\n")
        f.write("|-----|--------|--------|\n")
        
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for a in audit.anchors:
                if "C10" in a.name or "C08" in a.name or "Elevator" in a.name:
                    f.write(f"| {map_name} | {a.name} | Elevator-specific anchor |\n")
        
        f.write("\n## Tileset References to REMOVE from Room TMX\n\n")
        f.write("| Map | TSX Reference | firstgid | Reason |\n")
        f.write("|-----|---------------|----------|--------|\n")
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for ts in audit.tilesets:
                if "elevator" in ts.source.lower() or "airlock" in ts.source.lower():
                    f.write(f"| {map_name} | {ts.source} | {ts.firstgid} | Elevator-only tileset |\n")
        
        f.write("\n## Assets to PRESERVE (Shared by Rooms)\n\n")
        f.write("| Asset | Type | Used By | Reason |\n")
        f.write("|-------|------|---------|--------|\n")
        for d in asset_deps:
            if d.shared and not d.elevator_specific:
                f.write(f"| {d.tsx_path} | {d.dep_type} | {d.source_map} | Shared by multiple rooms |\n")
        
        f.write("\n## Assets to REMOVE (Elevator-Specific Only)\n\n")
        f.write("| Asset | Type | Reason |\n")
        f.write("|-------|------|--------|\n")
        for d in asset_deps:
            if d.elevator_specific:
                f.write(f"| {d.tsx_path} | {d.dep_type} | Exclusive to elevator system |\n")
        
        f.write("\n## Platform_*_door_landing Markers\n\n")
        f.write("These OneWayPlatform objects appear to be visual markers for elevator landing positions.\n")
        f.write("**MAIN does not support OneWayPlatform collision.**\n")
        f.write("Recommendation: Keep as visual decoration (rendered by GameMapRenderer) or remove if confusing.\n")
        f.write("Do NOT add collision logic - MAIN CollisionManager only reads 'Collision' layer.\n")
    
    print(f"  Generated: {path}")


def generate_tiled_work_plan(maps: Dict[str, MapAudit], anchor_results: List[AnchorValidationResult], 
                              reachability: Dict, archiv_haute_info: Dict):
    path = OUTPUT_DIR / "FINAL_TILED_WORK_PLAN.md"
    with open(path, "w") as f:
        f.write("# FINAL TILED WORK PLAN\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        f.write("**Ordre de travail manuel dans Tiled** — Ne pas automatiser.\n\n")
        
        f.write("## Phase 1: Supprimer les Références Ascenseur\n\n")
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for ts in audit.tilesets:
                if "elevator" in ts.source.lower() or "airlock" in ts.source.lower():
                    f.write(f"1. **{map_name}.tmx** → Tilesets → Supprimer: `{ts.source}` (firstgid={ts.firstgid})\n")
        
        f.write("\n## Phase 2: Corriger les Sorties (RoomTransition)\n\n")
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for t in audit.transitions:
                if t.handoff in ("elevator_station_transfer", "corridor_map", "use_existing_elevator_transfer") or \
                   t.connector_id in ("C08_A08_A09", "C10_A08_A03"):
                    f.write(f"2. **{map_name}.tmx** → Objet `{t.name}` →\n")
                    f.write(f"   - handoff: `{t.handoff}` → `room_map`\n")
                    f.write(f"   - connector_id: `{t.connector_id}` → (supprimer)\n")
                    f.write(f"   - requires: `{t.requires}` → `none`\n")
                    if not t.room_map and t.destination:
                        dest_map = f"Zone01_salle{int(t.destination[1:]):02d}/{t.destination}.tmx"
                        f.write(f"   - room_map: (vide) → `{dest_map}`\n")
                    f.write(f"\n")
        
        f.write("## Phase 3: Corriger A07→A08 (Requiert elevator_power)\n\n")
        f.write("3. **A07.tmx** → Objet `Exit_2_right` → requires: `elevator_power` → `none`\n")
        f.write("   - arrival_anchor: `A08_From_A07` ✓ (existe)\n")
        f.write("   - return_spawn_anchor: `A07_From_A08` ✓ (existe)\n")
        f.write("   - handoff: `room_map` ✓\n")
        f.write("   - room_map: `Zone01_salle08/A08.tmx` ✓\n\n")
        
        f.write("## Phase 4: Créer Connexion Directe A08↔A09 (Remplace C08)\n\n")
        f.write("4a. **A08.tmx** → Nouvelle sortie (Rectangle) vers A09:\n")
        f.write("   - Nom: `Exit_A09_Direct`\n")
        f.write("   - Position: Zone de connexion géométrique vers A09 (bas de A08, vers y≈800)\n")
        f.write("   - Type: RoomTransition\n")
        f.write("   - destination: `A09`\n")
        f.write("   - handoff: `room_map`\n")
        f.write("   - room_map: `Zone01_salle09/A09.tmx`\n")
        f.write("   - arrival_anchor: `A09_From_A08` (À CRÉER dans A09)\n")
        f.write("   - return_spawn_anchor: `A08_From_A09` (À CRÉER dans A08)\n")
        f.write("   - requires: `none`\n\n")
        f.write("4b. **A09.tmx** → Nouvelle sortie (Rectangle) vers A08:\n")
        f.write("   - Nom: `Exit_A08_Direct`\n")
        f.write("   - Position: Zone de connexion géométrique vers A08 (haut de A09, vers y≈0)\n")
        f.write("   - Type: RoomTransition\n")
        f.write("   - destination: `A08`\n")
        f.write("   - handoff: `room_map`\n")
        f.write("   - room_map: `Zone01_salle08/A08.tmx`\n")
        f.write("   - arrival_anchor: `A08_From_A09` (À CRÉER dans A08)\n")
        f.write("   - return_spawn_anchor: `A09_From_A08` (À CRÉER dans A09)\n")
        f.write("   - requires: `none`\n\n")
        
        f.write("## Phase 5: Créer Ancres Manquantes\n\n")
        f.write("5a. **A08.tmx** → Objet SpawnAnchor `A08_From_A09`:\n")
        f.write("   - Position: Près de la zone de sortie vers A09 (x≈32, y≈750)\n")
        f.write("   - Dimensions: 32x32\n")
        f.write("   - anchor_id: `A08_From_A09`\n")
        f.write("   - facing: `left` (vers l'intérieur)\n")
        f.write("   - support_checked: true\n")
        f.write("   - support_y_px: 780 (vérifier sol)\n\n")
        f.write("5b. **A09.tmx** → Objet SpawnAnchor `A09_From_A08`:\n")
        f.write("   - Position: Près de la zone de sortie vers A08 (x≈1200, y≈50)\n")
        f.write("   - Dimensions: 32x32\n")
        f.write("   - anchor_id: `A09_From_A08`\n")
        f.write("   - facing: `right`\n")
        f.write("   - support_checked: true\n")
        f.write("   - support_y_px: 80 (vérifier sol)\n\n")
        
        f.write("## Phase 6: (Optionnel) Connexion Directe A03↔A08 (Remplace C10)\n\n")
        f.write("6a. **A03.tmx** → Nouvelle sortie vers A08 (si jugé nécessaire):\n")
        f.write("   - arrival_anchor: `A08_From_A03` (À CRÉER dans A08)\n")
        f.write("   - return_spawn_anchor: `A03_From_A08` (À CRÉER dans A03)\n")
        f.write("   - Note: Parcours via A05-A06-A07 existe déjà (3 sauts)\n\n")
        
        f.write("## Phase 7: Corriger PlayerSpawn_A01\n\n")
        f.write("7. **A01.tmx** → Objet `PlayerSpawn_A01`:\n")
        f.write("   - AJOUTER propriété: `anchor_id` = `A01_PlayerSpawn`\n")
        f.write("   - Raison: Cohérence avec MapCatalog.findAnchor()\n\n")
        
        f.write("## Phase 8: Neutraliser Objets Ascenseur\n\n")
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for obj in audit.all_objects:
                if obj.object_class in ("ElevatorStation", "ElevatorPlatform", "OneWayMovingPlatform") or \
                   "Elevator" in obj.name:
                    f.write(f"8. **{map_name}.tmx** → Objet `{obj.name}` ({obj.object_class}):\n")
                    f.write(f"   - visible: false\n")
                    f.write(f"   - Supprimer propriétés: station_id, route, follows_object, etc.\n\n")
        
        f.write("## Phase 9: Supprimer Ancres Ascenseur Orphelines\n\n")
        for map_name in sorted(maps.keys()):
            audit = maps[map_name]
            for a in audit.anchors:
                if "C10" in a.name or "C08" in a.name or "Elevator" in a.name:
                    f.write(f"9. **{map_name}.tmx** → Supprimer ancre `{a.name}` ({a.anchor_id})\n")
        
        f.write("## Phase 10: Traiter ARCHIVE HAUTE (A04)\n\n")
        f.write("10. **A04.tmx** → Objet `Exit_2_top`:\n")
        f.write(f"   - destination actuelle: `ARCHIVE HAUTE`\n")
        f.write(f"   - handoff: `direct_room_handoff`\n")
        f.write(f"   - DECISION REQUISE: Connecter à map existante, créer nouvelle map, ou neutraliser\n\n")
        
        f.write("## Phase 11: Vérifications Visuelles Tiled\n\n")
        f.write("11. Pour CHAQUE salle:\n")
        f.write("   - [ ] Layer 'Collision' existe et contient des RectangleMapObjects\n")
        f.write("   - [ ] Property 'room_id' à la racine = nom de la salle (A01-A10)\n")
        f.write("   - [ ] Toutes les sorties ont arrival_anchor valide\n")
        f.write("   - [ ] Toutes les ancres ont anchor_id unique\n")
        f.write("   - [ ] Aucune référence C08/C10/elevator_power restante\n")
        f.write("   - [ ] Firstgid des tilesets cohérents (pas de trous)\n\n")
        
        f.write("## Phase 12: Tests LibGDX (Après Intégration)\n\n")
        f.write("12. Lancer `./gradlew lwjgl3:run`:\n")
        f.write("   - [ ] A01 charge, joueur spawn à PlayerSpawn_A01\n")
        f.write("   - [ ] A01→A02→A01 aller-retour fonctionne\n")
        f.write("   - [ ] A02→A03→A02 aller-retour fonctionne\n")
        f.write("   - [ ] A03→A04, A03→A05 fonctionnent\n")
        f.write("   - [ ] A07→A08 fonctionne SANS elevator_power\n")
        f.write("   - [ ] A08↔A09 direct fonctionne\n")
        f.write("   - [ ] A09→A10→A09 fonctionne\n")
        f.write("   - [ ] Collisions fonctionnent dans toutes les salles\n")
        f.write("   - [ ] Pas de retour immédiat sur aucune transition\n")
        f.write("   - [ ] A10→Zone B gate accessible\n")
    
    print(f"  Generated: {path}")


def generate_go_no_go(maps: Dict[str, MapAudit], anchor_results: List[AnchorValidationResult],
                       reachability: Dict, asset_deps: List[AssetDependency]):
    path = OUTPUT_DIR / "FINAL_GO_NO_GO.md"
    with open(path, "w") as f:
        f.write("# FINAL GO / NO-GO DECISION\n\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        
        # Count issues
        critical_issues = []
        warnings = []
        info_items = []
        
        # Check reachability
        if reachability['unreachable']:
            critical_issues.append(f"Rooms unreachable from A01: {', '.join(reachability['unreachable'])}")
        
        # Check anchor issues
        missing_anchors = [r for r in anchor_results if r.status == "ABSENTE"]
        if missing_anchors:
            critical_issues.append(f"{len(missing_anchors)} arrival anchors missing in destination maps")
        
        duplicate_anchors = [r for r in anchor_results if r.status == "DUPLIQUEE"]
        if duplicate_anchors:
            critical_issues.append(f"{len(duplicate_anchors)} duplicate anchors in destination maps")
        
        missing_returns = [r for r in anchor_results if r.status == "RETOUR_MANQUANT"]
        if missing_returns:
            critical_issues.append(f"{len(missing_returns)} return_spawn_anchor references missing")
        
        # A01 PlayerSpawn
        a01 = maps.get("A01")
        if a01:
            player_spawn = [a for a in a01.anchors if "PlayerSpawn" in a.name]
            if player_spawn and not player_spawn[0].anchor_id:
                warnings.append("PlayerSpawn_A01 missing anchor_id property (works by name fallback)")
        
        # Elevator references
        elevator_transitions = 0
        for audit in maps.values():
            for t in audit.transitions:
                if t.handoff in ("elevator_station_transfer", "corridor_map", "use_existing_elevator_transfer") or \
                   t.connector_id in ("C08_A08_A09", "C10_A08_A03"):
                    elevator_transitions += 1
        if elevator_transitions > 0:
            warnings.append(f"{elevator_transitions} transitions still reference elevator system")
        
        # ARCHIVE HAUTE
        a04 = maps.get("A04")
        if a04:
            for t in a04.transitions:
                if "ARCHIVE" in t.destination:
                    warnings.append(f"A04 Exit_2_top destination 'ARCHIVE HAUTE' unresolved")
        
        # Asset issues
        missing_assets = [d for d in asset_deps if not d.exists]
        if missing_assets:
            critical_issues.append(f"{len(missing_assets)} referenced assets not found")
        
        # OneWayPlatform
        owp_count = 0
        for audit in maps.values():
            for obj in audit.all_objects:
                if obj.object_class == "OneWayPlatform":
                    owp_count += 1
        if owp_count > 0:
            info_items.append(f"{owp_count} OneWayPlatform objects present - MAIN CollisionManager does not handle them (visual only)")
        
        # Decision
        f.write("## VERDICT\n\n")
        if critical_issues:
            f.write("### ❌ NO-GO\n\n")
            f.write("**Blocking issues must be resolved before Tiled corrections:**\n\n")
            for issue in critical_issues:
                f.write(f"- {issue}\n")
        else:
            f.write("### ✅ GO POUR CORRECTIONS TILED\n\n")
            f.write("No blocking issues. Proceed with manual Tiled corrections per FINAL_TILED_WORK_PLAN.md\n\n")
        
        f.write("\n## Conditions & Warnings\n\n")
        if warnings:
            f.write("**Warnings (non-blocking but must be addressed):**\n\n")
            for w in warnings:
                f.write(f"- {w}\n")
        
        if info_items:
            f.write("\n**Informational:**\n\n")
            for i in info_items:
                f.write(f"- {i}\n")
        
        f.write("\n## Required Resolutions Before GO\n\n")
        f.write("1. **A08↔A09 direct connection** — Must be created to replace C08 elevator\n")
        f.write("2. **A07→A08 requires=none** — Remove elevator_power dependency\n")
        f.write("3. **PlayerSpawn_A01 anchor_id** — Add for consistency\n")
        f.write("4. **All elevator transitions** — Convert to room_map or remove\n")
        f.write("5. **Elevator tileset refs** — Remove from A02-A10 TMX\n")
        f.write("6. **Elevator anchors** — Remove orphaned C08/C10 anchors\n")
        f.write("6. **ARCHIVE HAUTE** — Clarify or neutralize\n")
        f.write("7. **Verify all assets exist** — No missing PNG/TSX\n")
        
        f.write("\n## Post-Correction Validation Required\n\n")
        f.write("After Tiled corrections and integration:\n")
        f.write("- [ ] All 10 rooms load without error\n")
        f.write("- [ ] Full A01→A10 path traversable\n")
        f.write("- [ ] All aller-retour transitions work\n")
        f.write("- [ ] No immediate re-trigger bugs\n")
        f.write("- [ ] Collisions functional in all rooms\n")
        f.write("- [ ] Camera follows player correctly\n")
    
    print(f"  Generated: {path}")


# =============================================================================
# MAIN
# =============================================================================

def main():
    print("=" * 60)
    print("ORPHEUS/NÉRÉIDE-7 — FINAL AUDIT v2")
    print("=" * 60)
    
    # Git state
    print("\n📋 Git State Verification:")
    for name, path in [("MAIN", MAIN_REPO), ("WORKTREE_BACKUP", WORKTREE_BACKUP), ("TARGET", TARGET)]:
        try:
            import subprocess
            os.chdir(path)
            head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, timeout=5).stdout.strip()[:8]
            branch = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True, timeout=5).stdout.strip()
            status = subprocess.run(["git", "status", "--short"], capture_output=True, text=True, timeout=5).stdout.strip()
            print(f"  {name}: {path}")
            print(f"    Branch: {branch}, HEAD: {head}")
            print(f"    Status: {status[:200] if status else 'clean'}")
        except Exception as e:
            print(f"  {name}: Error - {e}")
    
    # Load maps
    print("\n📂 Loading TMX Maps...")
    maps = load_all_maps()
    print(f"  Total maps loaded: {len(maps)}")
    
    # Archive Haute analysis
    archiv_haute_info = {}
    a04 = maps.get("A04")
    if a04:
        for t in a04.transitions:
            if "ARCHIVE" in t.destination.upper():
                archiv_haute_info = {
                    "exit_name": t.name,
                    "destination": t.destination,
                    "handoff": t.handoff,
                    "arrival_anchor": t.arrival_anchor,
                    "return_spawn_anchor": t.return_spawn_anchor,
                    "requires": t.requires,
                    "connector_id": t.connector_id,
                    "position": f"({t.x}, {t.y}) {t.width}x{t.height}",
                    "analysis": "Destination 'ARCHIVE HAUTE' does not match any known room_id. handoff='direct_room_handoff' not handled by MAIN (only room_map, elevator_station_transfer, corridor_map, loading_room_transition). Likely incomplete/placeholder."
                }
    
    # Anchor validation
    print("\n🔍 Validating Anchors...")
    anchor_results = validate_anchors(maps)
    print(f"  Validation results: {len(anchor_results)} transitions checked")
    
    # Connectivity
    print("\n🕸️ Analyzing Connectivity...")
    graph_all = build_connectivity_graph(maps, exclude_elevators=False)
    graph_no_elev = build_connectivity_graph(maps, exclude_elevators=True)
    reachability = analyze_reachability(graph_no_elev)
    isolated_groups = find_isolated_groups(graph_no_elev)
    print(f"  Reachable from A01 (no elevators): {reachability['reachable']}")
    print(f"  Unreachable: {reachability['unreachable']}")
    print(f"  Isolated groups: {isolated_groups}")
    
    # Asset audit
    print("\n📦 Auditing Assets...")
    asset_deps = audit_assets(maps)
    print(f"  Asset dependencies: {len(asset_deps)}")
    
    # MAIN compatibility
    print("\n☕ Analyzing MAIN Compatibility...")
    main_findings = audit_main_compatibility()
    
    # Gameplay objects
    print("\n🎮 Classifying Gameplay Objects...")
    gameplay_objects = classify_gameplay_objects(maps, main_findings)
    
    # Coordinate audit
    print("\n📐 Auditing Coordinates...")
    coord_audit = audit_coordinates(main_findings)
    
    # Generate reports
    print("\n📝 Generating Reports...")
    generate_network_analysis(maps, anchor_results, reachability, isolated_groups, archiv_haute_info)
    generate_connectivity_csv(maps, anchor_results)
    generate_anchor_validation_report(anchor_results, maps)
    generate_coordinate_audit(coord_audit, main_findings)
    generate_asset_dependencies_csv(asset_deps)
    generate_gameplay_compatibility(gameplay_objects)
    generate_elevator_cleanup_plan(maps, asset_deps)
    generate_tiled_work_plan(maps, anchor_results, reachability, archiv_haute_info)
    generate_go_no_go(maps, anchor_results, reachability, asset_deps)
    
    # Copy script
    shutil.copy(__file__, OUTPUT_DIR / "audit_final_v2.py")
    
    print(f"\n✅ All reports generated in: {OUTPUT_DIR}")
    print("\n📋 Report Summary:")
    for f in sorted(OUTPUT_DIR.glob("*")):
        print(f"  - {f.name}")


if __name__ == "__main__":
    main()