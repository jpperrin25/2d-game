#!/usr/bin/env python3
"""
ORPHEUS/NÉRÉIDE-7 — Map Anchor Editor
Tools for auditing and editing SpawnAnchors in Zone 1 maps.

Usage:
  python3 tools/map_anchor_editor.py --audit
  python3 tools/map_anchor_editor.py --apply
"""

import os
import sys
import json
import csv
import xml.etree.ElementTree as ET
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any, Set
from datetime import datetime
import shutil
import argparse

# =============================================================================
# PATHS
# =============================================================================

TARGET = Path("/home/cobras/2DGame_develop_worktree")
MAPS_DIR = TARGET / "assets" / "maps"
TOOLS_DIR = TARGET / "tools"
WORK_DIR = TARGET / "map_anchor_work"
BACKUP_DIR = TARGET / "map_anchor_backups"
CONFIG_FILE = TOOLS_DIR / "map_anchor_config.json"

WORK_DIR.mkdir(parents=True, exist_ok=True)
BACKUP_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# DATA CLASSES
# =============================================================================

@dataclass
class AnchorInfo:
    map_name: str
    layer_name: str
    obj_id: int
    name: str
    anchor_id: str
    obj_class: str
    obj_type: str
    x: float
    y: float
    width: float
    height: float
    facing: str
    support_y_px: Optional[float]
    support_checked: bool
    source_connector: str
    properties: Dict[str, Any] = field(default_factory=dict)
    action: str = "UNKNOWN"
    justification: str = ""

@dataclass
class ChangeLogEntry:
    timestamp: str
    map_name: str
    layer_name: str
    object_id: int
    object_name: str
    change_type: str  # CREATE, UPDATE_PROPERTY, ADD_ANCHOR_ID, REMOVE
    property_name: str
    old_value: str
    new_value: str
    justification: str

# =============================================================================
# XML PARSER (preserves structure)
# =============================================================================

class TMXDocument:
    """Wrapper around ET.ElementTree that preserves formatting."""
    
    def __init__(self, filepath: Path):
        self.filepath = filepath
        self.tree = ET.parse(filepath)
        self.root = self.tree.getroot()
        # Note: ElementTree doesn't expose nsmap, skip namespace registration
    
    def find_objectgroup(self, name: str) -> Optional[ET.Element]:
        for og in self.root.findall("objectgroup"):
            if og.get("name") == name:
                return og
        return None
    
    def find_object(self, layer: ET.Element, obj_name: str) -> Optional[ET.Element]:
        for obj in layer.findall("object"):
            if obj.get("name") == obj_name:
                return obj
        return None
    
    def find_object_by_id(self, layer: ET.Element, obj_id: int) -> Optional[ET.Element]:
        for obj in layer.findall("object"):
            if int(obj.get("id", 0)) == obj_id:
                return obj
        return None
    
    def get_object_properties(self, obj: ET.Element) -> Dict[str, str]:
        props = {}
        props_elem = obj.find("properties")
        if props_elem is not None:
            for prop in props_elem.findall("property"):
                props[prop.get("name", "")] = prop.get("value", "")
        return props
    
    def set_object_property(self, obj: ET.Element, name: str, value: str, prop_type: str = "string"):
        props_elem = obj.find("properties")
        if props_elem is None:
            props_elem = ET.SubElement(obj, "properties")
        # Check if property exists
        for prop in props_elem.findall("property"):
            if prop.get("name") == name:
                prop.set("value", value)
                if prop_type:
                    prop.set("type", prop_type)
                return
        # Add new property
        new_prop = ET.SubElement(props_elem, "property")
        new_prop.set("name", name)
        new_prop.set("value", value)
        if prop_type:
            new_prop.set("type", prop_type)
    
    def remove_object_property(self, obj: ET.Element, name: str):
        props_elem = obj.find("properties")
        if props_elem is not None:
            for prop in props_elem.findall("property"):
                if prop.get("name") == name:
                    props_elem.remove(prop)
                    break
    
    def add_object(self, layer: ET.Element, obj_data: Dict[str, Any]) -> ET.Element:
        new_obj = ET.SubElement(layer, "object")
        for key, value in obj_data.items():
            if key != "properties":
                if value is not None:
                    new_obj.set(key, str(value))
        if "properties" in obj_data:
            props_elem = ET.SubElement(new_obj, "properties")
            for prop_name, prop_value in obj_data["properties"].items():
                prop = ET.SubElement(props_elem, "property")
                prop.set("name", prop_name)
                prop.set("value", str(prop_value))
        return new_obj
    
    def remove_object(self, layer: ET.Element, obj: ET.Element):
        layer.remove(obj)
    
    def get_next_object_id(self) -> int:
        next_id = int(self.root.get("nextobjectid", "1"))
        self.root.set("nextobjectid", str(next_id + 1))
        return next_id
    
    def save(self, filepath: Optional[Path] = None):
        if filepath is None:
            filepath = self.filepath
        # Pretty print
        self._indent(self.root)
        self.tree.write(filepath, encoding="utf-8", xml_declaration=True)
    
    def _indent(self, elem: ET.Element, level: int = 0):
        indent_str = "\n" + "  " * level
        if len(elem):
            if not elem.text or not elem.text.strip():
                elem.text = indent_str + "  "
            for child in elem:
                self._indent(child, level + 1)
            if not elem.tail or not elem.tail.strip():
                elem.tail = indent_str
        else:
            if level and (not elem.tail or not elem.tail.strip()):
                elem.tail = indent_str


# =============================================================================
# AUDIT FUNCTIONS
# =============================================================================

def load_config() -> Dict:
    with open(CONFIG_FILE) as f:
        return json.load(f)


def scan_all_anchors() -> List[AnchorInfo]:
    """Scan all 10 room maps for SpawnAnchor and Spawn objects."""
    anchors = []
    config = load_config()
    
    for i in range(1, 11):
        map_name = f"A{i:02d}"
        tmx_path = MAPS_DIR / f"Zone01_salle{i:02d}" / f"{map_name}.tmx"
        
        if not tmx_path.exists():
            print(f"WARNING: {tmx_path} not found")
            continue
        
        doc = TMXDocument(tmx_path)
        
        for og in doc.root.findall("objectgroup"):
            layer_name = og.get("name", "")
            for obj in og.findall("object"):
                obj_type = obj.get("type", "")
                obj_class = obj.get("class", "")
                obj_name = obj.get("name", "")
                
                # Check if it's an anchor/spawn
                is_anchor = (
                    obj_type.lower() in ("spawnanchor", "spawn_anchor") or
                    obj_class.lower() in ("spawnanchor", "spawn_anchor") or
                    "anchor" in obj_name.lower() or
                    "spawn" in obj_name.lower()
                )
                
                if not is_anchor:
                    continue
                
                props = doc.get_object_properties(obj)
                
                anchor = AnchorInfo(
                    map_name=map_name,
                    layer_name=layer_name,
                    obj_id=int(obj.get("id", 0)),
                    name=obj_name,
                    anchor_id=props.get("anchor_id", ""),
                    obj_class=obj_class,
                    obj_type=obj_type,
                    x=float(obj.get("x", 0)),
                    y=float(obj.get("y", 0)),
                    width=float(obj.get("width", 0)),
                    height=float(obj.get("height", 0)),
                    facing=props.get("facing", ""),
                    support_y_px=float(props["support_y_px"]) if "support_y_px" in props else None,
                    support_checked=props.get("support_checked", "false").lower() == "true",
                    source_connector=props.get("source_connector", ""),
                    properties=props,
                )
                anchors.append(anchor)
    
    return anchors


def audit_anchors() -> Dict:
    """Perform comprehensive audit of all anchors."""
    anchors = scan_all_anchors()
    config = load_config()
    
    # Build lookup
    anchor_by_map = {}
    for a in anchors:
        if a.map_name not in anchor_by_map:
            anchor_by_map[a.map_name] = {}
        key = a.anchor_id or a.name
        anchor_by_map[a.map_name][key] = a
    
    # Check against config
    results = {
        "anchors_found": [],
        "anchors_missing": [],
        "anchors_duplicate": [],
        "anchors_wrong_class": [],
        "anchors_verify": [],
        "actions_needed": [],
    }
    
    for cfg in config["anchors_to_verify"]:
        map_name = cfg["map"]
        name = cfg["name"]
        anchor_id = cfg["anchor_id"]
        
        found = anchor_by_map.get(map_name, {}).get(name) or anchor_by_map.get(map_name, {}).get(anchor_id)
        
        if found:
            # Verify properties
            issues = []
            if found.anchor_id != anchor_id:
                issues.append(f"anchor_id mismatch: expected '{anchor_id}', got '{found.anchor_id}'")
            if found.obj_class != cfg["class"]:
                issues.append(f"class mismatch: expected '{cfg['class']}', got '{found.obj_class}'")
            if abs(found.x - cfg["x"]) > 0.1:
                issues.append(f"x mismatch: expected {cfg['x']}, got {found.x}")
            if abs(found.y - cfg["y"]) > 0.1:
                issues.append(f"y mismatch: expected {cfg['y']}, got {found.y}")
            if found.facing != cfg["facing"]:
                issues.append(f"facing mismatch: expected '{cfg['facing']}', got '{found.facing}'")
            
            if issues:
                results["anchors_verify"].append({
                    "map": map_name,
                    "name": name,
                    "anchor_id": anchor_id,
                    "expected": cfg,
                    "found": asdict(found),
                    "issues": issues,
                    "action": cfg["action"],
                })
            else:
                results["anchors_found"].append({
                    "map": map_name,
                    "name": name,
                    "anchor_id": anchor_id,
                    "status": "OK",
                    "action": cfg["action"],
                })
        else:
            results["anchors_missing"].append({
                "map": map_name,
                "name": name,
                "anchor_id": anchor_id,
                "expected": cfg,
                "action": cfg["action"],
            })
    
    # Check for duplicates
    for map_name, anchors_dict in anchor_by_map.items():
        for key, anchor in anchors_dict.items():
            # Count how many have same anchor_id
            same_id = [a for k, a in anchors_dict.items() if a.anchor_id == anchor.anchor_id and anchor.anchor_id]
            if len(same_id) > 1:
                results["anchors_duplicate"].append({
                    "map": map_name,
                    "anchor_id": anchor.anchor_id,
                    "objects": [a.name for a in same_id],
                })
    
    # Check anchors to remove
    for rm in config["anchors_to_remove"]:
        map_name = rm["map"]
        for name in rm["anchor_names"]:
            if map_name in anchor_by_map and name in anchor_by_map[map_name]:
                results["actions_needed"].append({
                    "map": map_name,
                    "name": name,
                    "action": "REMOVE",
                    "reason": rm["reason"],
                })
    
    # Check transition updates
    for tu in config["transitions_to_update"]:
        map_name = tu["map"]
        exit_name = tu["exit_name"]
        
        # Find transition and check if update is needed
        doc = None
        needs_update = False
        for i in range(1, 11):
            if f"A{i:02d}" == map_name:
                tmx_path = MAPS_DIR / f"Zone01_salle{i:02d}" / f"{map_name}.tmx"
                if tmx_path.exists():
                    doc = TMXDocument(tmx_path)
                    break
        
        if doc:
            for og in doc.root.findall("objectgroup"):
                obj = doc.find_object(og, exit_name)
                if obj:
                    props = doc.get_object_properties(obj)
                    for prop_name, new_val in tu["changes"].items():
                        old_val = props.get(prop_name, "")
                        if old_val != new_val:
                            needs_update = True
                            break
                    if needs_update:
                        break
        
        if needs_update:
            results["actions_needed"].append({
                "map": tu["map"],
                "exit_name": tu["exit_name"],
                "action": "UPDATE_TRANSITION",
                "changes": tu["changes"],
                "reason": tu["reason"],
            })
    
    return results


def generate_audit_report(audit_results: Dict) -> str:
    """Generate markdown audit report."""
    lines = []
    lines.append("# ANCHOR AUDIT REPORT")
    lines.append(f"Generated: {datetime.now().isoformat()}")
    lines.append("")
    
    lines.append("## Summary")
    lines.append(f"- Anchors OK: {len(audit_results['anchors_found'])}")
    lines.append(f"- Anchors missing: {len(audit_results['anchors_missing'])}")
    lines.append(f"- Anchors with issues: {len(audit_results['anchors_verify'])}")
    lines.append(f"- Duplicate anchors: {len(audit_results['anchors_duplicate'])}")
    lines.append(f"- Anchors to remove: {len(audit_results['actions_needed'])}")
    lines.append("")
    
    # OK anchors
    if audit_results["anchors_found"]:
        lines.append("## Anchors Verified OK")
        lines.append("")
        lines.append("| Map | Name | anchor_id | Action |")
        lines.append("|-----|------|-----------|--------|")
        for a in audit_results["anchors_found"]:
            lines.append(f"| {a['map']} | {a['name']} | {a['anchor_id']} | {a['action']} |")
        lines.append("")
    
    # Missing anchors
    if audit_results["anchors_missing"]:
        lines.append("## Missing Anchors")
        lines.append("")
        lines.append("| Map | Name | anchor_id | Action | Justification |")
        lines.append("|-----|------|-----------|--------|---------------|")
        for a in audit_results["anchors_missing"]:
            just = a["expected"].get("justification", "")
            lines.append(f"| {a['map']} | {a['name']} | {a['anchor_id']} | {a['action']} | {just} |")
        lines.append("")
    
    # Anchors with issues
    if audit_results["anchors_verify"]:
        lines.append("## Anchors Needing Verification/Correction")
        lines.append("")
        for a in audit_results["anchors_verify"]:
            lines.append(f"### {a['map']} - {a['name']} ({a['anchor_id']})")
            lines.append(f"**Action**: {a['action']}")
            lines.append("**Issues**:")
            for issue in a["issues"]:
                lines.append(f"- {issue}")
            lines.append("")
    
    # Duplicates
    if audit_results["anchors_duplicate"]:
        lines.append("## Duplicate Anchors")
        lines.append("")
        lines.append("| Map | anchor_id | Objects |")
        lines.append("|-----|-----------|---------|")
        for d in audit_results["anchors_duplicate"]:
            lines.append(f"| {d['map']} | {d['anchor_id']} | {', '.join(d['objects'])} |")
        lines.append("")
    
    # Actions needed
    if audit_results["actions_needed"]:
        lines.append("## Actions Required")
        lines.append("")
        for a in audit_results["actions_needed"]:
            lines.append(f"- **{a['map']}**: {a.get('name', a.get('exit_name', 'N/A'))} — {a['action']} — {a['reason']}")
        lines.append("")
    
    return "\n".join(lines)


# =============================================================================
# APPLY FUNCTIONS
# =============================================================================

def apply_changes(dry_run: bool = False) -> List[ChangeLogEntry]:
    """Apply all configured changes to TMX files."""
    config = load_config()
    changelog = []
    timestamp = datetime.now().isoformat()
    
    # Process each map
    for i in range(1, 11):
        map_name = f"A{i:02d}"
        tmx_path = MAPS_DIR / f"Zone01_salle{i:02d}" / f"{map_name}.tmx"
        
        if not tmx_path.exists():
            print(f"SKIP: {tmx_path} not found")
            continue
        
        # Create backup
        backup_path = BACKUP_DIR / f"{map_name}.tmx.{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        shutil.copy2(tmx_path, backup_path)
        print(f"Backup: {backup_path}")
        
        doc = TMXDocument(tmx_path)
        
        # 1. Add/Update anchor_id for PlayerSpawn_A01 (in Gameplay layer)
        if map_name == "A01":
            # Try Connector arrival anchors first, then Gameplay
            for layer_name in ["Connector arrival anchors", "Gameplay"]:
                layer = doc.find_objectgroup(layer_name)
                if layer:
                    obj = doc.find_object(layer, "PlayerSpawn_A01")
                    if obj:
                        old_id = obj.get("name", "")
                        props = doc.get_object_properties(obj)
                        old_anchor_id = props.get("anchor_id", "")
                        if old_anchor_id != "A01_PlayerSpawn":
                            if not dry_run:
                                doc.set_object_property(obj, "anchor_id", "A01_PlayerSpawn")
                            changelog.append(ChangeLogEntry(
                                timestamp=timestamp,
                                map_name=map_name,
                                layer_name=layer.get("name", ""),
                                object_id=int(obj.get("id", 0)),
                                object_name=obj.get("name", ""),
                                change_type="ADD_ANCHOR_ID",
                                property_name="anchor_id",
                                old_value=old_anchor_id or "(empty)",
                                new_value="A01_PlayerSpawn",
                                justification="Initial player spawn needs explicit anchor_id for MapCatalog consistency"
                            ))
                        break
        
        # 2. Create missing anchors
        for cfg in config["anchors_to_verify"]:
            if cfg["map"] != map_name:
                continue
            if cfg["action"] != "CREATE":
                continue
            
            layer = doc.find_objectgroup(cfg["layer"])
            if not layer:
                print(f"ERROR: Layer '{cfg['layer']}' not found in {map_name}")
                continue
            
            # Check if already exists
            existing = doc.find_object(layer, cfg["name"])
            if existing:
                print(f"SKIP: Anchor {cfg['name']} already exists in {map_name}")
                continue
            
            # Create new anchor
            obj_id = doc.get_next_object_id()
            obj_data = {
                "id": str(obj_id),
                "name": cfg["name"],
                "type": cfg["class"],
                "x": str(cfg["x"]),
                "y": str(cfg["y"]),
                "width": str(cfg["width"]),
                "height": str(cfg["height"]),
                "visible": "true",
            }
            if cfg["class"]:
                obj_data["class"] = cfg["class"]
            
            props = {
                "anchor_id": cfg["anchor_id"],
            }
            if cfg["facing"]:
                props["facing"] = cfg["facing"]
            if cfg["support_y_px"] is not None:
                props["support_y_px"] = str(cfg["support_y_px"])
                props["support_checked"] = "true"
            if cfg["source_connector"]:
                props["source_connector"] = cfg["source_connector"]
            
            obj_data["properties"] = props
            
            if not dry_run:
                doc.add_object(layer, obj_data)
            
            changelog.append(ChangeLogEntry(
                timestamp=timestamp,
                map_name=map_name,
                layer_name=cfg["layer"],
                object_id=obj_id,
                object_name=cfg["name"],
                change_type="CREATE",
                property_name="*",
                old_value="(none)",
                new_value=f"anchor_id={cfg['anchor_id']}, pos=({cfg['x']},{cfg['y']})",
                justification=cfg["justification"]
            ))
            print(f"CREATE: {map_name}.{cfg['name']} at ({cfg['x']},{cfg['y']})")
        
        # 3. Update properties on existing anchors
        for cfg in config["anchors_to_verify"]:
            if cfg["map"] != map_name:
                continue
            if cfg["action"] not in ("VERIFY", "ADD_ANCHOR_ID", "VERIFY_MISSING"):
                continue
            
            layer = doc.find_objectgroup(cfg["layer"])
            if not layer:
                continue
            
            obj = doc.find_object(layer, cfg["name"])
            if not obj:
                if cfg["action"] == "VERIFY_MISSING":
                    print(f"WARNING: Expected anchor {cfg['name']} not found in {map_name}")
                continue
            
            # Update anchor_id if needed
            if cfg["action"] == "ADD_ANCHOR_ID" or (cfg["action"] == "VERIFY" and cfg.get("anchor_id")):
                props = doc.get_object_properties(obj)
                old_anchor_id = props.get("anchor_id", "")
                if old_anchor_id != cfg["anchor_id"]:
                    if not dry_run:
                        doc.set_object_property(obj, "anchor_id", cfg["anchor_id"])
                    changelog.append(ChangeLogEntry(
                        timestamp=timestamp,
                        map_name=map_name,
                        layer_name=layer.get("name", ""),
                        object_id=int(obj.get("id", 0)),
                        object_name=obj.get("name", ""),
                        change_type="UPDATE_PROPERTY",
                        property_name="anchor_id",
                        old_value=old_anchor_id or "(empty)",
                        new_value=cfg["anchor_id"],
                        justification=f"Ensure anchor_id matches transition reference"
                    ))
            
            # Update other properties if they differ
            for prop_name in ["facing", "support_y_px", "support_checked", "source_connector"]:
                expected = cfg.get(prop_name)
                if expected is None:
                    continue
                if prop_name == "support_y_px" and expected is None:
                    continue
                
                props = doc.get_object_properties(obj)
                old_val = props.get(prop_name, "")
                expected_str = str(expected).lower() if isinstance(expected, bool) else str(expected)
                if old_val != expected_str:
                    if not dry_run:
                        doc.set_object_property(obj, prop_name, expected_str, 
                            "bool" if isinstance(expected, bool) else "float" if prop_name == "support_y_px" else "string")
                    changelog.append(ChangeLogEntry(
                        timestamp=timestamp,
                        map_name=map_name,
                        layer_name=layer.get("name", ""),
                        object_id=int(obj.get("id", 0)),
                        object_name=obj.get("name", ""),
                        change_type="UPDATE_PROPERTY",
                        property_name=prop_name,
                        old_value=old_val or "(empty)",
                        new_value=expected_str,
                        justification=f"Align with transition requirements"
                    ))
        
        # 4. Remove elevator anchors (search all objectgroups)
        for rm in config["anchors_to_remove"]:
            if rm["map"] != map_name:
                continue
            
            # Search all objectgroups
            for og in doc.root.findall("objectgroup"):
                layer_name = og.get("name", "")
                for name in rm["anchor_names"]:
                    obj = doc.find_object(og, name)
                    if obj:
                        obj_id = int(obj.get("id", 0))
                        if not dry_run:
                            doc.remove_object(og, obj)
                        changelog.append(ChangeLogEntry(
                            timestamp=timestamp,
                            map_name=map_name,
                            layer_name=layer_name,
                            object_id=obj_id,
                            object_name=name,
                            change_type="REMOVE",
                            property_name="*",
                            old_value=f"anchor_id={obj.get('name')}",
                            new_value="(removed)",
                            justification=rm["reason"]
                        ))
                        print(f"REMOVE: {map_name}.{name} from {layer_name}")
        
        # 5. Update transitions
        for tu in config["transitions_to_update"]:
            if tu["map"] != map_name:
                continue
            
            # Find transition object (could be in any objectgroup)
            for og in doc.root.findall("objectgroup"):
                obj = doc.find_object(og, tu["exit_name"])
                if obj:
                    for prop_name, new_val in tu["changes"].items():
                        props = doc.get_object_properties(obj)
                        old_val = props.get(prop_name, "")
                        if old_val != new_val:
                            if not dry_run:
                                doc.set_object_property(obj, prop_name, new_val)
                            changelog.append(ChangeLogEntry(
                                timestamp=timestamp,
                                map_name=map_name,
                                layer_name=og.get("name", ""),
                                object_id=int(obj.get("id", 0)),
                                object_name=obj.get("name", ""),
                                change_type="UPDATE_PROPERTY",
                                property_name=prop_name,
                                old_value=old_val or "(empty)",
                                new_value=new_val,
                                justification=tu["reason"]
                            ))
                    break
        
        # Save modified file
        if not dry_run:
            doc.save(tmx_path)
            print(f"SAVED: {tmx_path}")
    
    return changelog


def generate_changelog_report(changelog: List[ChangeLogEntry]) -> str:
    lines = []
    lines.append("# ANCHOR CHANGE LOG")
    lines.append(f"Generated: {datetime.now().isoformat()}")
    lines.append(f"Total changes: {len(changelog)}")
    lines.append("")
    
    by_type = {}
    for c in changelog:
        if c.change_type not in by_type:
            by_type[c.change_type] = []
        by_type[c.change_type].append(c)
    
    for change_type in ["CREATE", "ADD_ANCHOR_ID", "UPDATE_PROPERTY", "REMOVE"]:
        if change_type in by_type:
            lines.append(f"## {change_type}")
            lines.append("")
            lines.append("| Map | Layer | Object ID | Name | Property | Old | New | Justification |")
            lines.append("|-----|-------|-----------|------|----------|-----|-----|---------------|")
            for c in by_type[change_type]:
                lines.append(f"| {c.map_name} | {c.layer_name} | {c.object_id} | {c.object_name} | {c.property_name} | {c.old_value} | {c.new_value} | {c.justification} |")
            lines.append("")
    
    return "\n".join(lines)


def generate_before_after_csv(changelog: List[ChangeLogEntry], audit_before: Dict) -> str:
    path = WORK_DIR / "ANCHOR_BEFORE_AFTER.csv"
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Map", "Object", "Property", "Before", "After", "ChangeType", "Justification"])
        for c in changelog:
            writer.writerow([c.map_name, c.object_name, c.property_name, c.old_value, c.new_value, c.change_type, c.justification])
    return str(path)


def generate_validation_summary(changelog: List[ChangeLogEntry], audit_before: Dict, audit_after: Dict) -> str:
    lines = []
    lines.append("# ANCHOR VALIDATION SUMMARY")
    lines.append(f"Generated: {datetime.now().isoformat()}")
    lines.append("")
    
    lines.append("## Before vs After")
    lines.append(f"- Anchors OK before: {len(audit_before['anchors_found'])}")
    lines.append(f"- Anchors missing before: {len(audit_before['anchors_missing'])}")
    lines.append(f"- Anchors with issues before: {len(audit_before['anchors_verify'])}")
    lines.append(f"- Anchors OK after: {len(audit_after['anchors_found'])}")
    lines.append(f"- Anchors missing after: {len(audit_after['anchors_missing'])}")
    lines.append(f"- Anchors with issues after: {len(audit_after['anchors_verify'])}")
    lines.append("")
    
    lines.append("## Changes Applied")
    by_type = {}
    for c in changelog:
        by_type[c.change_type] = by_type.get(c.change_type, 0) + 1
    for ct, count in sorted(by_type.items()):
        lines.append(f"- {ct}: {count}")
    lines.append("")
    
    lines.append("## Verification Checklist")
    lines.append("- [ ] All 10 maps have valid XML")
    lines.append("- [ ] PlayerSpawn_A01 has anchor_id=A01_PlayerSpawn")
    lines.append("- [ ] A08_From_A09 created in A08")
    lines.append("- [ ] A09_From_A08 created in A09")
    lines.append("- [ ] A03_From_A05 verified/created in A03")
    lines.append("- [ ] Elevator anchors removed (C08/C10)")
    lines.append("- [ ] A07 Exit_2_right requires=none")
    lines.append("- [ ] All transition return_spawn_anchors exist in source maps")
    lines.append("- [ ] No duplicate anchor_ids in any map")
    lines.append("- [ ] All TMX files parse without error")
    lines.append("")
    
    return "\n".join(lines)


# =============================================================================
# MAIN
# =============================================================================

def main():
    parser = argparse.ArgumentParser(description="Map Anchor Editor for Zone 1")
    parser.add_argument("--audit", action="store_true", help="Run audit only")
    parser.add_argument("--apply", action="store_true", help="Apply changes")
    parser.add_argument("--dry-run", action="store_true", help="Simulate apply without writing")
    args = parser.parse_args()
    
    if not args.audit and not args.apply:
        print("Usage: --audit or --apply required")
        return 1
    
    print("=" * 60)
    print("ORPHEUS/NÉRÉIDE-7 — Map Anchor Editor")
    print("=" * 60)
    
    # Run audit first
    print("\n📋 Running audit...")
    audit_before = audit_anchors()
    report = generate_audit_report(audit_before)
    report_path = WORK_DIR / "ANCHOR_AUDIT_BEFORE.md"
    report_path.write_text(report)
    print(f"Audit report: {report_path}")
    
    # Generate change plan
    plan_path = WORK_DIR / "ANCHOR_CHANGE_PLAN.md"
    plan_content = f"""# ANCHOR CHANGE PLAN
Generated: {datetime.now().isoformat()}

## Planned Changes

### Anchors to CREATE
"""
    for a in audit_before["anchors_missing"]:
        if a["action"] == "CREATE":
            plan_content += f"- **{a['map']}.{a['name']}** (anchor_id={a['anchor_id']}) — {a['expected'].get('justification', '')}\n"
    
    plan_content += "\n### Anchor IDs to ADD\n"
    for a in audit_before["anchors_missing"]:
        if a["action"] == "ADD_ANCHOR_ID":
            plan_content += f"- **{a['map']}.{a['name']}** → anchor_id={a['anchor_id']}\n"
    
    plan_content += "\n### Anchors to VERIFY/CORRECT\n"
    for a in audit_before["anchors_verify"]:
        plan_content += f"- **{a['map']}.{a['name']}** — {a['action']}: {', '.join(a['issues'])}\n"
    
    plan_content += "\n### Anchors to REMOVE (elevator)\n"
    for a in audit_before["actions_needed"]:
        if a["action"] == "REMOVE":
            plan_content += f"- **{a['map']}.{a['name']}** — {a['reason']}\n"
    
    plan_content += "\n### Transitions to UPDATE\n"
    for a in audit_before["actions_needed"]:
        if a["action"] == "UPDATE_TRANSITION":
            plan_content += f"- **{a['map']}.{a['exit_name']}** — {a['changes']} — {a['reason']}\n"
    
    plan_path.write_text(plan_content)
    print(f"Change plan: {plan_path}")
    
    if args.audit and not args.apply:
        print("\n✅ Audit complete. Use --apply to execute changes.")
        return 0
    
    # Apply changes
    print("\n🔧 Applying changes...")
    dry_run = args.dry_run
    if dry_run:
        print("DRY RUN MODE - no files will be modified")
    
    changelog = apply_changes(dry_run=dry_run)
    
    # Save changelog
    changelog_path = WORK_DIR / "ANCHOR_CHANGE_LOG.md"
    changelog_path.write_text(generate_changelog_report(changelog))
    print(f"Change log: {changelog_path}")
    
    # Run audit again
    print("\n📋 Running post-apply audit...")
    audit_after = audit_anchors()
    after_report = generate_audit_report(audit_after)
    after_path = WORK_DIR / "ANCHOR_AUDIT_AFTER.md"
    after_path.write_text(after_report)
    print(f"After audit: {after_path}")
    
    # Generate before/after CSV
    csv_path = generate_before_after_csv(changelog, audit_before)
    print(f"Before/After CSV: {csv_path}")
    
    # Generate validation summary
    summary_path = WORK_DIR / "ANCHOR_VALIDATION_SUMMARY.md"
    summary_path.write_text(generate_validation_summary(changelog, audit_before, audit_after))
    print(f"Validation summary: {summary_path}")
    
    # Copy script and config to work dir for record
    shutil.copy(__file__, WORK_DIR / "map_anchor_editor.py")
    shutil.copy(CONFIG_FILE, WORK_DIR / "map_anchor_config.json")
    
    print(f"\n✅ All reports in: {WORK_DIR}")
    print(f"Backups in: {BACKUP_DIR}")
    
    if dry_run:
        print("\n⚠️  DRY RUN COMPLETE - No files were modified.")
        print("Run with --apply to execute changes.")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())