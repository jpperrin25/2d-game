#!/usr/bin/env python3
"""
prepare_map_merge.py - Audit and prepare TMX map merge for ORPHEUS project.

Sources:
- MAIN: Gameplay reference (never modify)
- WORKTREE BACKUP: Assets/maps reference (never modify) 
- TARGET: develop-pre-main (merge destination)
- SYNC: Screens only (brique 3)

This script performs audit only - NO file modifications.
"""

import os
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import List, Dict, Optional, Any
from collections import defaultdict
import shutil
from datetime import datetime

# =============================================================================
# CONFIGURATION - STRICTLY DEFINED SOURCES
# =============================================================================

MAIN_REPO = Path("/home/cobras/2DGame_develop_worktree")
WORKTREE_BACKUP = Path("/home/cobras/2DGame_develop_worktree_backup_20261121_165853")
TARGET_REPO = Path("/home/cobras/2DGame_develop_worktree")
SYNC_REPO = Path("/home/cobras/pré-msc jean-philippe perrin/2D Game/MyFirstLibGDXGame_SYNC")

# Output directory
OUTPUT_DIR = TARGET_REPO / "map_audit_output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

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
    gid: Optional[int] = None
    properties: Dict[str, Any] = field(default_factory=dict)
    visible: bool = True
    rotation: float = 0.0

@dataclass
class TiledLayer:
    id: int
    name: str
    type: str  # tilelayer, objectgroup, imagelayer
    visible: bool
    opacity: float
    x: float
    y: float
    width: int = 0
    height: int = 0
    tilewidth: int = 0
    tileheight: int = 0
    data_encoding: str = ""
    data_compression: str = ""
    objects: List[TiledObject] = field(default_factory=list)
    image_source: str = ""
    image_width: int = 0
    image_height: int = 0
    offsetx: float = 0.0
    offsety: float = 0.0

@dataclass
class TilesetRef:
    firstgid: int
    source: str
    name: str = ""

@dataclass
class ImageLayerRef:
    id: int
    name: str
    source: str
    width: int
    height: int
    offsetx: float
    offsety: float
    visible: bool
    opacity: float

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
class MapAudit:
    source_path: str
    relative_path: str
    map_name: str
    # Map metadata
    version: str
    tiled_version: str
    orientation: str
    render_order: str
    width: int
    height: int
    tilewidth: int
    tileheight: int
    infinite: bool
    next_layer_id: int
    next_object_id: int
    # Properties
    properties: MapProperties
    # Tilesets
    tilesets: List[TilesetRef] = field(default_factory=list)
    # Layers
    layers: List[TiledLayer] = field(default_factory=list)
    # Image layers
    image_layers: List[ImageLayerRef] = field(default_factory=list)
    # Analysis
    collision_objects: List[TiledObject] = field(default_factory=list)
    spawn_anchors: List[TiledObject] = field(default_factory=list)
    doors: List[TiledObject] = field(default_factory=list)
    enemies: List[TiledObject] = field(default_factory=list)
    items: List[TiledObject] = field(default_factory=list)
    # Dependencies
    tileset_dependencies: List[str] = field(default_factory=list)
    image_dependencies: List[str] = field(default_factory=list)
    # Anomalies
    anomalies: List[str] = field(default_factory=list)
    # Destination
    destination_path: str = ""

@dataclass
class DependencyInfo:
    type: str  # tileset, image, tsx
    source_path: str
    referenced_by: List[str] = field(default_factory=list)
    exists: bool = True
    resolved_path: str = ""
    missing: bool = False

# =============================================================================
# GIT AUDIT
# =============================================================================

def audit_git_repos():
    """Audit all git repositories and worktrees."""
    print("\n=== GIT REPOSITORY AUDIT ===")
    
    repos = {
        "MAIN": MAIN_REPO,
        "WORKTREE_BACKUP": WORKTREE_BACKUP,
        "TARGET": TARGET_REPO,
        "SYNC": SYNC_REPO,
    }
    
    audit = {}
    for name, path in repos.items():
        info = {"path": str(path), "exists": path.exists()}
        if path.exists():
            git_dir = path / ".git"
            if git_dir.exists():
                if git_dir.is_file():
                    # Worktree
                    with open(git_dir) as f:
                        content = f.read().strip()
                    info["type"] = "worktree"
                    info["gitdir"] = content.replace("gitdir: ", "").strip()
                else:
                    info["type"] = "repo"
            else:
                info["type"] = "directory"
            
            # Try to get git info
            try:
                import subprocess
                os.chdir(path)
                result = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, timeout=5)
                if result.returncode == 0:
                    info["head"] = result.stdout.strip()
                result = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True, timeout=5)
                if result.returncode == 0:
                    info["branch"] = result.stdout.strip()
                result = subprocess.run(["git", "status", "--short"], capture_output=True, text=True, timeout=5)
                info["status"] = result.stdout.strip() if result.returncode == 0 else "error"
            except Exception as e:
                info["git_error"] = str(e)
        audit[name] = info
        print(f"  {name}: {info.get('type', 'unknown')} - HEAD: {info.get('head', 'N/A')} - Branch: {info.get('branch', 'N/A')}")
        if info.get("status"):
            print(f"    Status: {info['status'][:200]}")
    
    return audit

# =============================================================================
# TMX PARSING
# =============================================================================

def parse_tmx(filepath: Path) -> Optional[MapAudit]:
    """Parse a TMX file and extract all relevant information."""
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
    except ET.ParseError as e:
        print(f"  ERROR parsing {filepath}: {e}")
        return None
    
    audit = MapAudit(
        source_path=str(filepath),
        relative_path=str(filepath.relative_to(WORKTREE_BACKUP)),
        map_name=filepath.stem,
        version=root.get("version", ""),
        tiled_version=root.get("tiledversion", ""),
        orientation=root.get("orientation", "orthogonal"),
        render_order=root.get("renderorder", "right-down"),
        width=int(root.get("width", 0)),
        height=int(root.get("height", 0)),
        tilewidth=int(root.get("tilewidth", 0)),
        tileheight=int(root.get("tileheight", 0)),
        infinite=root.get("infinite", "0") == "1",
        next_layer_id=int(root.get("nextlayerid", 0)),
        next_object_id=int(root.get("nextobjectid", 0)),
        properties=MapProperties(),
    )
    
    # Properties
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
        if source:
            audit.tileset_dependencies.append(source)
    
    # Image layers
    for il in root.findall("imagelayer"):
        img = il.find("image")
        audit.image_layers.append(ImageLayerRef(
            id=int(il.get("id", 0)),
            name=il.get("name", ""),
            source=img.get("source", "") if img is not None else "",
            width=int(il.get("width", 0)),
            height=int(il.get("height", 0)),
            offsetx=float(il.get("offsetx", 0)),
            offsety=float(il.get("offsety", 0)),
            visible=il.get("visible", "1") == "1",
            opacity=float(il.get("opacity", 1.0)),
        ))
        if img is not None and img.get("source"):
            audit.image_dependencies.append(img.get("source"))
    
    # Layers
    for layer_elem in root.findall("layer"):
        layer = TiledLayer(
            id=int(layer_elem.get("id", 0)),
            name=layer_elem.get("name", ""),
            type="tilelayer",
            visible=layer_elem.get("visible", "1") == "1",
            opacity=float(layer_elem.get("opacity", 1.0)),
            x=float(layer_elem.get("x", 0)),
            y=float(layer_elem.get("y", 0)),
        )
        data = layer_elem.find("data")
        if data is not None:
            layer.data_encoding = data.get("encoding", "")
            layer.data_compression = data.get("compression", "")
        audit.layers.append(layer)
    
    # Object groups
    for og in root.findall("objectgroup"):
        layer = TiledLayer(
            id=int(og.get("id", 0)),
            name=og.get("name", ""),
            type="objectgroup",
            visible=og.get("visible", "1") == "1",
            opacity=float(og.get("opacity", 1.0)),
            x=float(og.get("x", 0)),
            y=float(og.get("y", 0)),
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
            )
            # Properties
            props = obj_elem.find("properties")
            if props is not None:
                for prop in props.findall("property"):
                    obj.properties[prop.get("name", "")] = prop.get("value", "")
            # Class attribute
            cls = obj_elem.get("class", "")
            if cls:
                obj.properties["class"] = cls
            layer.objects.append(obj)
            
            # Categorize objects
            obj_type = obj.type or obj.properties.get("class", "") or obj.properties.get("type", "")
            obj_name = obj.name.lower()
            
            if "collision" in obj_type.lower() or obj_type.lower() in ["solid", "platform"]:
                audit.collision_objects.append(obj)
            if "spawn" in obj_name or "anchor" in obj_name or obj_type.lower() in ["spawnanchor", "spawn_anchor"]:
                audit.spawn_anchors.append(obj)
            if "door" in obj_name or "exit" in obj_name or obj_type.lower() in ["door", "exit"]:
                audit.doors.append(obj)
            if "enemy" in obj_name or obj_type.lower() in ["enemy"]:
                audit.enemies.append(obj)
            if "item" in obj_name or obj_type.lower() in ["item", "collectible"]:
                audit.items.append(obj)
        
        audit.layers.append(layer)
    
    # Resolve destination path in target
    rel = filepath.relative_to(WORKTREE_BACKUP / "assets" / "maps")
    audit.destination_path = str(TARGET_REPO / "assets" / "maps" / rel)
    
    return audit

def audit_all_maps():
    """Audit all TMX maps in WORKTREE BACKUP."""
    print("\n=== MAP AUDIT ===")
    
    maps_dir = WORKTREE_BACKUP / "assets" / "maps"
    tmx_files = list(maps_dir.rglob("*.tmx"))
    
    # Filter out backups - only keep files NOT in any _backups or backups directory
    main_maps = [f for f in tmx_files if not any(part in ("_backups", "backups") for part in f.parts)]
    
    print(f"Found {len(main_maps)} main TMX files (excluding backups)")
    
    audits = []
    for tmx in sorted(main_maps):
        print(f"  Parsing: {tmx.relative_to(WORKTREE_BACKUP)}")
        audit = parse_tmx(tmx)
        if audit:
            audits.append(audit)
            print(f"    {audit.map_name}: {audit.width}x{audit.height} tiles, {audit.tilewidth}x{audit.tileheight}px, "
                  f"{len(audit.layers)} layers, {len(audit.tilesets)} tilesets, "
                  f"{len(audit.collision_objects)} collision objects, "
                  f"{len(audit.spawn_anchors)} anchors, "
                  f"{len(audit.doors)} doors, "
                  f"{len(audit.enemies)} enemies")
            if audit.anomalies:
                for a in audit.anomalies:
                    print(f"    ANOMALY: {a}")
    
    return audits

# =============================================================================
# DEPENDENCY RESOLUTION
# =============================================================================

def resolve_dependencies(audits: List[MapAudit]):
    """Resolve all tileset and image dependencies."""
    print("\n=== DEPENDENCY RESOLUTION ===")
    
    dep_map = {}
    
    for audit in audits:
        # Tileset dependencies
        for ts in audit.tilesets:
            if ts.source:
                dep_key = ts.source
                if dep_key not in dep_map:
                    # Resolve path
                    if ts.source.startswith("../"):
                        # Relative to map file
                        map_dir = Path(audit.source_path).parent
                        resolved = (map_dir / ts.source).resolve()
                    else:
                        resolved = (WORKTREE_BACKUP / ts.source).resolve()
                    
                    dep_map[dep_key] = DependencyInfo(
                        type="tileset",
                        source_path=ts.source,
                        referenced_by=[audit.map_name],
                        resolved_path=str(resolved),
                        exists=resolved.exists(),
                        missing=not resolved.exists(),
                    )
                else:
                    dep_map[dep_key].referenced_by.append(audit.map_name)
        
        # Image dependencies
        for img_dep in audit.image_dependencies:
            dep_key = img_dep
            if dep_key not in dep_map:
                if img_dep.startswith("../"):
                    map_dir = Path(audit.source_path).parent
                    resolved = (map_dir / img_dep).resolve()
                else:
                    resolved = (WORKTREE_BACKUP / img_dep).resolve()
                
                dep_map[dep_key] = DependencyInfo(
                    type="image",
                    source_path=img_dep,
                    referenced_by=[audit.map_name],
                    resolved_path=str(resolved),
                    exists=resolved.exists(),
                    missing=not resolved.exists(),
                )
            else:
                dep_map[dep_key].referenced_by.append(audit.map_name)
    
    # Check TSX files for their image dependencies
    tsx_files = list(WORKTREE_BACKUP.rglob("*.tsx"))
    for tsx in tsx_files:
        try:
            tree = ET.parse(tsx)
            root = tree.getroot()
            img = root.find("image")
            if img is not None and img.get("source"):
                img_source = img.get("source")
                dep_key = img_source
                if dep_key not in dep_map:
                    if img_source.startswith("../"):
                        tsx_dir = tsx.parent
                        resolved = (tsx_dir / img_source).resolve()
                    else:
                        resolved = (WORKTREE_BACKUP / img_source).resolve()
                    dep_map[dep_key] = DependencyInfo(
                        type="tsx_image",
                        source_path=img_source,
                        referenced_by=[str(tsx.relative_to(WORKTREE_BACKUP))],
                        resolved_path=str(resolved),
                        exists=resolved.exists(),
                        missing=not resolved.exists(),
                    )
        except Exception as e:
            print(f"  Warning: Could not parse TSX {tsx}: {e}")
    
    print(f"Resolved {len(dep_map)} unique dependencies")
    missing = [d for d in dep_map.values() if d.missing]
    if missing:
        print(f"  MISSING DEPENDENCIES ({len(missing)}):")
        for m in missing:
            print(f"    {m.type}: {m.source_path} -> {m.resolved_path} (referenced by: {', '.join(m.referenced_by)})")
    else:
        print("  All dependencies resolved successfully!")
    
    return dep_map

# =============================================================================
# COMPATIBILITY ANALYSIS
# =============================================================================

def analyze_compatibility(audits: List[MapAudit]):
    """Analyze LibGDX compatibility."""
    print("\n=== LIBGDX COMPATIBILITY ANALYSIS ===")
    
    issues = []
    
    for audit in audits:
        # Check tile size
        if audit.tilewidth != 16 or audit.tileheight != 16:
            issues.append(f"{audit.map_name}: Non-standard tile size {audit.tilewidth}x{audit.tileheight} (expected 16x16)")
        
        # Check map dimensions
        if audit.width == 0 or audit.height == 0:
            issues.append(f"{audit.map_name}: Zero map dimensions")
        
        # Check collision layer
        collision_layers = [l for l in audit.layers if l.type == "objectgroup" and "collision" in l.name.lower()]
        if not collision_layers:
            issues.append(f"{audit.map_name}: No collision layer found")
        else:
            for cl in collision_layers:
                if not cl.objects:
                    issues.append(f"{audit.map_name}: Collision layer '{cl.name}' has no objects")
                for obj in cl.objects:
                    if obj.width == 0 or obj.height == 0:
                        issues.append(f"{audit.map_name}: Collision object '{obj.name}' has zero dimensions")
        
        # Check spawn anchors
        if not audit.spawn_anchors:
            issues.append(f"{audit.map_name}: No spawn anchors found")
        else:
            for anchor in audit.spawn_anchors:
                if "anchor_id" not in anchor.properties and "anchor_id" not in anchor.name:
                    issues.append(f"{audit.map_name}: Anchor '{anchor.name}' missing anchor_id property")
        
        # Check doors/transitions
        for door in audit.doors:
            dest = door.properties.get("destination")
            handoff = door.properties.get("handoff")
            if not dest and not handoff:
                issues.append(f"{audit.map_name}: Door '{door.name}' missing destination/handoff")
        
        # Check coordinate system (Tiled uses top-left origin, Y down)
        # LibGDX uses bottom-left origin, Y up
        # Conversion needed: y_libgdx = map_height_px - y_tiled - height
        map_height_px = audit.height * audit.tileheight
        for obj in audit.collision_objects + audit.spawn_anchors + audit.doors:
            # Flag if object Y coordinate seems wrong for LibGDX
            if obj.y < 0 or obj.y > map_height_px:
                issues.append(f"{audit.map_name}: Object '{obj.name}' Y={obj.y} outside map bounds (0-{map_height_px})")
    
    if issues:
        print(f"  COMPATIBILITY ISSUES ({len(issues)}):")
        for issue in issues:
            print(f"    {issue}")
    else:
        print("  No major compatibility issues detected")
    
    return issues

# =============================================================================
# REPORT GENERATION
# =============================================================================

def generate_reports(audits: List[MapAudit], dep_map: Dict[str, DependencyInfo], 
                     git_audit: Dict, compat_issues: List[str]):
    """Generate all required report files."""
    print("\n=== GENERATING REPORTS ===")
    
    timestamp = datetime.now().isoformat()
    
    # 1. MAP_AUDIT_REPORT.md
    md_path = OUTPUT_DIR / "MAP_AUDIT_REPORT.md"
    with open(md_path, "w") as f:
        f.write(f"# MAP AUDIT REPORT\n\n")
        f.write(f"Generated: {timestamp}\n\n")
        f.write(f"## Summary\n\n")
        f.write(f"- Maps audited: {len(audits)}\n")
        f.write(f"- Dependencies: {len(dep_map)}\n")
        f.write(f"- Missing dependencies: {sum(1 for d in dep_map.values() if d.missing)}\n")
        f.write(f"- Compatibility issues: {len(compat_issues)}\n\n")
        
        f.write(f"## Git Repository Status\n\n")
        for name, info in git_audit.items():
            f.write(f"### {name}\n")
            f.write(f"- Path: {info['path']}\n")
            f.write(f"- Type: {info.get('type', 'unknown')}\n")
            f.write(f"- HEAD: {info.get('head', 'N/A')}\n")
            f.write(f"- Branch: {info.get('branch', 'N/A')}\n")
            f.write(f"- Status: {info.get('status', 'N/A')[:200]}\n\n")
        
        f.write(f"## Maps Inventory\n\n")
        f.write(f"| Map | Dimensions | Tile Size | Layers | Tilesets | Collision Objects | Anchors | Doors | Enemies |\n")
        f.write(f"|-----|------------|-----------|--------|----------|-------------------|---------|-------|---------|\n")
        for audit in audits:
            f.write(f"| {audit.map_name} | {audit.width}x{audit.height} | {audit.tilewidth}x{audit.tileheight} | "
                    f"{len(audit.layers)} | {len(audit.tilesets)} | {len(audit.collision_objects)} | "
                    f"{len(audit.spawn_anchors)} | {len(audit.doors)} | {len(audit.enemies)} |\n")
        
        f.write(f"\n## Detailed Map Analysis\n\n")
        for audit in audits:
            f.write(f"### {audit.map_name}\n\n")
            f.write(f"- **Path**: `{audit.source_path}`\n")
            f.write(f"- **Destination**: `{audit.destination_path}`\n")
            f.write(f"- **Map Size**: {audit.width} x {audit.height} tiles ({audit.width * audit.tilewidth} x {audit.height * audit.tileheight} px)\n")
            f.write(f"- **Tile Size**: {audit.tilewidth} x {audit.tileheight} px\n")
            f.write(f"- **Orientation**: {audit.orientation}, Render Order: {audit.render_order}\n")
            f.write(f"- **Properties**:\n")
            for k, v in audit.properties.raw.items():
                f.write(f"  - {k}: {v}\n")
            f.write(f"- **Tilesets** ({len(audit.tilesets)}):\n")
            for ts in audit.tilesets:
                f.write(f"  - GID {ts.firstgid}: {ts.source} ({ts.name})\n")
            f.write(f"- **Layers** ({len(audit.layers)}):\n")
            for layer in audit.layers:
                f.write(f"  - [{layer.type}] {layer.name} (visible={layer.visible}, opacity={layer.opacity})")
                if layer.objects:
                    f.write(f" - {len(layer.objects)} objects")
                f.write("\n")
            f.write(f"- **Collision Objects** ({len(audit.collision_objects)}):\n")
            for obj in audit.collision_objects:
                f.write(f"  - {obj.name} ({obj.type}) at ({obj.x}, {obj.y}) {obj.width}x{obj.height}\n")
            f.write(f"- **Spawn Anchors** ({len(audit.spawn_anchors)}):\n")
            for obj in audit.spawn_anchors:
                f.write(f"  - {obj.name} at ({obj.x}, {obj.y}) props: {obj.properties}\n")
            f.write(f"- **Doors/Transitions** ({len(audit.doors)}):\n")
            for obj in audit.doors:
                f.write(f"  - {obj.name} at ({obj.x}, {obj.y}) dest={obj.properties.get('destination')} handoff={obj.properties.get('handoff')}\n")
            f.write(f"- **Enemies** ({len(audit.enemies)}):\n")
            for obj in audit.enemies:
                f.write(f"  - {obj.name} at ({obj.x}, {obj.y}) props: {obj.properties}\n")
            f.write(f"- **Image Layers** ({len(audit.image_layers)}):\n")
            for il in audit.image_layers:
                f.write(f"  - {il.name}: {il.source} ({il.width}x{il.height}) offset({il.offsetx},{il.offsety})\n")
            if audit.anomalies:
                f.write(f"- **Anomalies**:\n")
                for a in audit.anomalies:
                    f.write(f"  - {a}\n")
            f.write("\n")
        
        if compat_issues:
            f.write(f"## Compatibility Issues\n\n")
            for issue in compat_issues:
                f.write(f"- {issue}\n")
            f.write("\n")
    
    print(f"  Generated: {md_path}")
    
    # 2. MAP_MANIFEST.json
    manifest = {
        "generated": timestamp,
        "maps": [asdict(audit) for audit in audits],
    }
    manifest_path = OUTPUT_DIR / "MAP_MANIFEST.json"
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2, default=str)
    print(f"  Generated: {manifest_path}")
    
    # 3. MAP_DEPENDENCIES.json
    deps = {
        "generated": timestamp,
        "dependencies": {k: asdict(v) for k, v in dep_map.items()},
    }
    deps_path = OUTPUT_DIR / "MAP_DEPENDENCIES.json"
    with open(deps_path, "w") as f:
        json.dump(deps, f, indent=2, default=str)
    print(f"  Generated: {deps_path}")
    
    # 4. MAP_MERGE_PLAN.md
    merge_path = OUTPUT_DIR / "MAP_MERGE_PLAN.md"
    with open(merge_path, "w") as f:
        f.write(f"# MAP MERGE PLAN\n\n")
        f.write(f"Generated: {timestamp}\n\n")
        f.write(f"## Strategy\n\n")
        f.write(f"1. Copy all main TMX maps from WORKTREE BACKUP to TARGET\n")
        f.write(f"2. Copy all tilesets (TSX + JSON) preserving directory structure\n")
        f.write(f"3. Copy all image assets referenced by TMX/TSX\n")
        f.write(f"4. Verify all dependencies resolve in TARGET\n")
        f.write(f"5. Update MapCatalog paths if needed\n\n")
        
        f.write(f"## Maps to Merge\n\n")
        f.write(f"| Source Map | Destination | Action |\n")
        f.write(f"|------------|-------------|--------|\n")
        for audit in audits:
            dest_rel = Path(audit.destination_path).relative_to(TARGET_REPO)
            f.write(f"| `{audit.relative_path}` | `{dest_rel}` | Copy |\n")
        
        f.write(f"\n## Tilesets to Merge\n\n")
        tsx_files = list(WORKTREE_BACKUP.rglob("*.tsx"))
        for tsx in sorted(tsx_files):
            rel = tsx.relative_to(WORKTREE_BACKUP)
            dest = TARGET_REPO / rel
            f.write(f"- `{rel}` -> `{dest}`\n")
        
        f.write(f"\n## Dependencies Summary\n\n")
        f.write(f"- Total unique dependencies: {len(dep_map)}\n")
        f.write(f"- Missing: {sum(1 for d in dep_map.values() if d.missing)}\n")
        f.write(f"- Types: {', '.join(set(d.type for d in dep_map.values()))}\n\n")
        
        if compat_issues:
            f.write(f"## Pre-Merge Fixes Required\n\n")
            for issue in compat_issues:
                f.write(f"- {issue}\n")
            f.write("\n")
        
        f.write(f"## Validation Checklist\n\n")
        f.write(f"- [ ] All TMX files copied\n")
        f.write(f"- [ ] All TSX files copied\n")
        f.write(f"- [ ] All referenced images copied\n")
        f.write(f"- [ ] No missing dependencies\n")
        f.write(f"- [ ] MapCatalog paths updated\n")
        f.write(f"- [ ] GameScreen loads maps correctly\n")
        f.write(f"- [ ] Collision detection works in all rooms\n")
        f.write(f"- [ ] Spawn anchors position correctly\n")
        f.write(f"- [ ] Transitions work between rooms\n")
    
    print(f"  Generated: {merge_path}")
    
    # 5. MAP_VALIDATION_CHECKLIST.md
    checklist_path = OUTPUT_DIR / "MAP_VALIDATION_CHECKLIST.md"
    with open(checklist_path, "w") as f:
        f.write(f"# MAP VALIDATION CHECKLIST\n\n")
        f.write(f"Generated: {timestamp}\n\n")
        f.write(f"## Pre-Merge Validation\n\n")
        f.write(f"- [ ] WORKTREE BACKUP integrity verified\n")
        f.write(f"- [ ] All main TMX files identified (12 maps)\n")
        f.write(f"- [ ] All tilesets (TSX + JSON) identified\n")
        f.write(f"- [ ] All image dependencies resolved\n")
        f.write(f"- [ ] No missing dependencies\n")
        f.write(f"- [ ] Compatibility issues documented\n\n")
        
        f.write(f"## Per-Map Validation\n\n")
        for audit in audits:
            f.write(f"### {audit.map_name}\n\n")
            f.write(f"- [ ] TMX file copied to target\n")
            f.write(f"- [ ] All tilesets available in target\n")
            f.write(f"- [ ] All image layers load correctly\n")
            f.write(f"- [ ] Collision layer '{[l.name for l in audit.layers if l.type=='objectgroup' and 'collision' in l.name.lower()]}' has objects\n")
            f.write(f"- [ ] Spawn anchors present: {len(audit.spawn_anchors)}\n")
            for anchor in audit.spawn_anchors:
                f.write(f"  - [ ] Anchor `{anchor.name}` at ({anchor.x}, {anchor.y})\n")
            f.write(f"- [ ] Doors/transitions: {len(audit.doors)}\n")
            for door in audit.doors:
                f.write(f"  - [ ] Door `{door.name}` -> {door.properties.get('destination')} (handoff: {door.properties.get('handoff')})\n")
            f.write(f"\n")
        
        f.write(f"## Post-Merge Functional Tests\n\n")
        f.write(f"- [ ] GameScreen loads A01 without error\n")
        f.write(f"- [ ] Player spawns at correct anchor in A01\n")
        f.write(f"- [ ] Collision detection works on FloorSolid\n")
        f.write(f"- [ ] Player can move horizontally without clipping\n")
        f.write(f"- [ ] Player jumps and lands correctly\n")
        f.write(f"- [ ] Transitions A01->A02 work\n")
        f.write(f"- [ ] Player spawns at correct anchor in A02\n")
        f.write(f"- [ ] All Zone 1 rooms load and connect\n")
        f.write(f"- [ ] Corridor transitions (C08, C10) work\n")
        f.write(f"- [ ] Enemy spawns work in each room\n")
        f.write(f"- [ ] Camera follows player correctly\n")
    
    print(f"  Generated: {checklist_path}")
    
    # 6. Script copy
    script_path = OUTPUT_DIR / "prepare_map_merge.py"
    shutil.copy(__file__, script_path)
    print(f"  Generated: {script_path}")

# =============================================================================
# MAIN
# =============================================================================

def main():
    print("=" * 60)
    print("ORPHEUS - MAP MERGE PREPARATION AUDIT")
    print("=" * 60)
    print(f"WORKTREE BACKUP: {WORKTREE_BACKUP}")
    print(f"TARGET: {TARGET_REPO}")
    print(f"OUTPUT: {OUTPUT_DIR}")
    
    # 1. Git audit
    git_audit = audit_git_repos()
    
    # 2. Map audit
    audits = audit_all_maps()
    
    # 3. Dependency resolution
    dep_map = resolve_dependencies(audits)
    
    # 4. Compatibility analysis
    compat_issues = analyze_compatibility(audits)
    
    # 5. Generate reports
    generate_reports(audits, dep_map, git_audit, compat_issues)
    
    # Summary
    print("\n" + "=" * 60)
    print("AUDIT COMPLETE")
    print("=" * 60)
    print(f"Maps audited: {len(audits)}")
    print(f"Dependencies: {len(dep_map)}")
    print(f"Missing deps: {sum(1 for d in dep_map.values() if d.missing)}")
    print(f"Compat issues: {len(compat_issues)}")
    print(f"Reports in: {OUTPUT_DIR}")
    print("\nDRY-RUN COMPLETE - No files modified.")
    print("Ready for authorization to proceed with actual merge.")

if __name__ == "__main__":
    main()