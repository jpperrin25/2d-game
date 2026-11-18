#!/usr/bin/env python3
"""Validate and package ORPHEUS character animation sources without editing them."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def safe_id(value: str, label: str) -> None:
    if not re.fullmatch(r"[a-z][a-z0-9_-]*", value):
        raise ValueError(f"{label} must match [a-z][a-z0-9_-]*: {value!r}")


def load_rgba_png(path: Path, expected_size: tuple[int, int] | None = None):
    if not path.is_file():
        raise ValueError(f"Source file missing: {path}")
    with Image.open(path) as src:
        src.load()
        if src.format != "PNG":
            raise ValueError(f"Expected PNG, got {src.format}: {path}")
        if src.mode != "RGBA":
            raise ValueError(f"Expected RGBA with alpha channel, got {src.mode}: {path}")
        if expected_size and src.size != expected_size:
            raise ValueError(f"Expected {expected_size[0]}x{expected_size[1]}, got {src.size}: {path}")
        return src.copy()


def frame_bounds(image: Image.Image) -> tuple[int, int, int, int] | None:
    return image.getchannel("A").getbbox()


def digest_record(path: Path, root: Path, image: Image.Image) -> dict:
    return {"path": rel(path, root), "sha256": sha256(path), "format": "PNG",
            "width": image.width, "height": image.height, "mode": image.mode,
            "alpha_channel": "A" in image.getbands(),
            "opaque_bounds_xyxy": list(frame_bounds(image)) if frame_bounds(image) else None}


def create_contact_sheet(frames: list[Image.Image], columns: int, scale: int, gap: int) -> Image.Image:
    w, h = frames[0].size
    rows = (len(frames) + columns - 1) // columns
    cell_w, cell_h = w * scale, h * scale
    board = Image.new("RGBA", (columns * cell_w + (columns + 1) * gap,
                                rows * (cell_h + 28) + (rows + 1) * gap), (35, 39, 48, 255))
    draw = ImageDraw.Draw(board)
    for i, frame in enumerate(frames):
        x = gap + (i % columns) * cell_w
        y = gap + (i // columns) * (cell_h + 28)
        draw_checker(board, x, y, cell_w, cell_h)
        board.alpha_composite(frame.resize((cell_w, cell_h), Image.Resampling.NEAREST), (x, y))
        draw.text((x + 3, y + cell_h + 6), f"{i + 1:02d}", fill=(240, 240, 245, 255))
    return board


def draw_checker(board: Image.Image, x: int, y: int, width: int, height: int) -> None:
    draw = ImageDraw.Draw(board)
    size = 8
    for cy in range(y, y + height, size):
        for cx in range(x, x + width, size):
            if ((cx - x) // size + (cy - y) // size) % 2:
                draw.rectangle((cx, cy, min(cx + size - 1, x + width - 1), min(cy + size - 1, y + height - 1)), fill=(75, 80, 92, 255))


def remove_edge_background(frame: Image.Image, settings: dict) -> Image.Image:
    """Remove baked brown board pixels connected to crop edges; retain dark outlines."""
    ranges = settings.get("remove_edge_background_rgb_ranges")
    if not ranges:
        return frame
    if len(ranges) != 3 or any(len(channel) != 2 for channel in ranges):
        raise ValueError("remove_edge_background_rgb_ranges must contain three [min,max] pairs")
    pixels = frame.load()
    width, height = frame.size
    candidates = set()
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            if (a and all(int(bounds[0]) <= value <= int(bounds[1]) for value, bounds in zip((r, g, b), ranges))
                    and r >= g * 1.08 and g >= b * 0.85):
                candidates.add((x, y))
    stack = [(x, y) for x, y in candidates if x in (0, width - 1) or y in (0, height - 1)]
    removed = set(stack)
    while stack:
        x, y = stack.pop()
        for ny in range(max(0, y - 1), min(height, y + 2)):
            for nx in range(max(0, x - 1), min(width, x + 2)):
                point = (nx, ny)
                if point in candidates and point not in removed:
                    removed.add(point)
                    stack.append(point)
    cleaned = frame.copy()
    cleaned_pixels = cleaned.load()
    for x, y in removed:
        r, g, b, _ = cleaned_pixels[x, y]
        cleaned_pixels[x, y] = (r, g, b, 0)
    return cleaned


def normalize_frame(frame: Image.Image, target_size: tuple[int, int], settings: dict) -> Image.Image:
    mode = settings.get("mode", "fit_content")
    threshold = int(settings.get("alpha_threshold", 1))
    if not 0 <= threshold <= 255:
        raise ValueError("normalization.alpha_threshold must be between 0 and 255")
    alpha = frame.getchannel("A").point(lambda value: 255 if value >= threshold else 0)
    frame = frame.copy()
    frame.putalpha(alpha)
    frame = remove_edge_background(frame, settings)
    alpha = frame.getchannel("A")
    resampling = {"nearest": Image.Resampling.NEAREST, "lanczos": Image.Resampling.LANCZOS, "bicubic": Image.Resampling.BICUBIC}
    method_name = settings.get("resampling", "lanczos")
    if method_name not in resampling:
        raise ValueError(f"Unsupported normalization.resampling: {method_name}")
    if mode == "scale_cell":
        frame = frame.resize(target_size, resampling[method_name])
        if settings.get("alpha_output", "binary") == "binary":
            frame.putalpha(frame.getchannel("A").point(lambda value: 255 if value >= 128 else 0))
        elif settings.get("alpha_output") != "preserve":
            raise ValueError("normalization.alpha_output must be 'binary' or 'preserve'")
        if settings.get("remove_detached_alpha", False):
            frame.putalpha(keep_largest_alpha_component(frame.getchannel("A")))
        return frame
    if mode == "fixed_scale":
        bounds = alpha.getbbox()
        if not bounds:
            raise ValueError("Source frame is fully transparent after alpha threshold")
        frame = frame.crop(bounds)
        if "scale_factor" in settings:
            scale = float(settings["scale_factor"])
        else:
            scale = float(settings["target_reference_height_px"]) / float(settings["source_reference_height_px"])
        if scale <= 0:
            raise ValueError("normalization.scale_factor must be positive")
        size = (max(1, round(frame.width * scale)), max(1, round(frame.height * scale)))
        if size[0] > target_size[0] or size[1] > target_size[1]:
            raise ValueError(f"Fixed-scale frame {size} exceeds target canvas {target_size}")
        frame = frame.resize(size, resampling[method_name])
        if settings.get("alpha_output", "binary") == "binary":
            frame.putalpha(frame.getchannel("A").point(lambda value: 255 if value >= 128 else 0))
        elif settings.get("alpha_output") != "preserve":
            raise ValueError("normalization.alpha_output must be 'binary' or 'preserve'")
        if settings.get("remove_detached_alpha", False):
            frame.putalpha(keep_largest_alpha_component(frame.getchannel("A")))
        canvas = Image.new("RGBA", target_size, (0, 0, 0, 0))
        if settings.get("anchor", "bottom_center") == "bottom_center":
            anchor_x, anchor_y = map(int, settings.get("anchor_px", [target_size[0] // 2, target_size[1] - 1]))
            offset = (anchor_x - size[0] // 2, anchor_y + 1 - size[1])
        elif settings.get("anchor") == "center":
            offset = ((target_size[0] - size[0]) // 2, (target_size[1] - size[1]) // 2)
        else:
            raise ValueError(f"Unsupported normalization.anchor: {settings.get('anchor')}")
        canvas.alpha_composite(frame, offset)
        return canvas
    if mode != "fit_content":
        raise ValueError(f"Unsupported normalization.mode: {mode}")
    bounds = alpha.getbbox()
    if not bounds:
        raise ValueError("Source cell is fully transparent after alpha threshold")
    frame = frame.crop(bounds)
    fit_w, fit_h = map(int, settings.get("fit_within_px", target_size))
    if fit_w < 1 or fit_h < 1 or fit_w > target_size[0] or fit_h > target_size[1]:
        raise ValueError("normalization.fit_within_px must fit inside frame_size_px")
    scale = min(fit_w / frame.width, fit_h / frame.height)
    size = (max(1, round(frame.width * scale)), max(1, round(frame.height * scale)))
    frame = frame.resize(size, resampling[method_name])
    if settings.get("alpha_output", "binary") == "binary":
        frame.putalpha(frame.getchannel("A").point(lambda value: 255 if value >= 128 else 0))
    elif settings.get("alpha_output") != "preserve":
        raise ValueError("normalization.alpha_output must be 'binary' or 'preserve'")
    if settings.get("remove_detached_alpha", False):
        frame.putalpha(keep_largest_alpha_component(frame.getchannel("A")))
    anchor = settings.get("anchor", "center")
    canvas = Image.new("RGBA", target_size, (0, 0, 0, 0))
    if anchor == "bottom_center":
        anchor_x, anchor_y = map(int, settings.get("anchor_px", [target_size[0] // 2, target_size[1] - 1]))
        offset = (anchor_x - size[0] // 2, anchor_y + 1 - size[1])
    elif anchor == "center":
        offset = ((target_size[0] - size[0]) // 2, (target_size[1] - size[1]) // 2)
    else:
        raise ValueError(f"Unsupported normalization.anchor: {anchor}")
    canvas.alpha_composite(frame, offset)
    return canvas


def keep_largest_alpha_component(alpha: Image.Image) -> Image.Image:
    pixels = alpha.load()
    width, height = alpha.size
    visited: set[tuple[int, int]] = set()
    largest: list[tuple[int, int]] = []
    for sy in range(height):
        for sx in range(width):
            if pixels[sx, sy] == 0 or (sx, sy) in visited:
                continue
            component = []
            stack = [(sx, sy)]
            visited.add((sx, sy))
            while stack:
                x, y = stack.pop()
                component.append((x, y))
                for ny in range(max(0, y - 1), min(height, y + 2)):
                    for nx in range(max(0, x - 1), min(width, x + 2)):
                        if pixels[nx, ny] and (nx, ny) not in visited:
                            visited.add((nx, ny))
                            stack.append((nx, ny))
            if len(component) > len(largest):
                largest = component
    cleaned = Image.new("L", (width, height), 0)
    cleaned_pixels = cleaned.load()
    for x, y in largest:
        cleaned_pixels[x, y] = 255
    return cleaned


def shift_frame(frame: Image.Image, offset: tuple[int, int]) -> Image.Image:
    dx, dy = map(int, offset)
    width, height = frame.size
    left, top = max(0, -dx), max(0, -dy)
    right, bottom = min(width, width - dx), min(height, height - dy)
    canvas = Image.new("RGBA", frame.size, (0, 0, 0, 0))
    if left < right and top < bottom:
        canvas.alpha_composite(frame.crop((left, top, right, bottom)), (max(0, dx), max(0, dy)))
    return canvas


def backup_existing(paths: list[Path], backup_root: Path, root: Path) -> Path | None:
    existing = [p for p in paths if p.exists()]
    if not existing:
        return None
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup = backup_root / stamp
    backup.mkdir(parents=True, exist_ok=False)
    records = []
    for path in existing:
        relative = Path(rel(path, root))
        destination = backup / relative if not relative.is_absolute() else backup / "external" / path.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        before = sha256(path) if path.is_file() else None
        shutil.move(str(path), str(destination))
        after = sha256(destination) if destination.is_file() else None
        if before != after:
            raise RuntimeError(f"Backup verification failed: {path}")
        records.append({"original": rel(path, root), "backup": str(destination), "sha256": after})
    (backup / "backup_manifest.json").write_text(json.dumps({"created_utc": stamp, "files": records}, indent=2) + "\n")
    return backup


def run(config_path: Path, replace: bool) -> dict:
    config_path = config_path.resolve()
    root = config_path.parents[3]
    config = json.loads(config_path.read_text())
    character, animation = config["character_id"], config["animation"]
    safe_id(character, "character_id"); safe_id(animation, "animation")
    source = config["source"]
    frame_w, frame_h = map(int, config["frame_size_px"])
    expected_size = (frame_w, frame_h)
    paths: list[Path] = []
    frames: list[Image.Image] = []
    source_records: list[dict] = []

    if source["type"] == "frames":
        paths = [(root / p).resolve() for p in source["files"]]
        if not paths:
            raise ValueError("Source frame list is empty")
        prefix = config["filename_prefix"]
        for index, path in enumerate(paths, 1):
            image = load_rgba_png(path, expected_size)
            frames.append(image)
            source_records.append(digest_record(path, root, image))
            if config.get("require_sequential_names", False):
                expected = f"{prefix}{index:02d}.png"
                if path.name != expected:
                    raise ValueError(f"Frame order/name mismatch: expected {expected}, got {path.name}")
    elif source["type"] == "grid_sheet":
        path = (root / source["file"]).resolve()
        sheet = load_rgba_png(path)
        columns, rows = int(source["columns"]), int(source["rows"])
        if columns < 1 or rows < 1:
            raise ValueError("Grid rows and columns must be positive")
        if "column_edges_px" in source or "row_edges_px" in source:
            x_edges = list(map(int, source.get("column_edges_px", [])))
            y_edges = list(map(int, source.get("row_edges_px", [])))
            if len(x_edges) != columns + 1 or len(y_edges) != rows + 1:
                raise ValueError("Explicit grid edges must contain columns+1 and rows+1 boundaries")
            if x_edges[0] != 0 or x_edges[-1] != sheet.width or y_edges[0] != 0 or y_edges[-1] != sheet.height:
                raise ValueError("Explicit grid edges must span the complete source image")
            if any(b <= a for a, b in zip(x_edges, x_edges[1:])) or any(b <= a for a, b in zip(y_edges, y_edges[1:])):
                raise ValueError("Explicit grid edges must be strictly increasing")
            cell_widths = [b - a for a, b in zip(x_edges, x_edges[1:])]
            cell_heights = [b - a for a, b in zip(y_edges, y_edges[1:])]
            if max(cell_widths) - min(cell_widths) > 1 or max(cell_heights) - min(cell_heights) > 1:
                raise ValueError("Explicit grid cell dimensions may vary by at most one pixel")
        else:
            if sheet.width % columns or sheet.height % rows:
                raise ValueError("Sheet dimensions are not evenly divisible by configured grid; provide explicit pixel edges")
            x_edges = [i * (sheet.width // columns) for i in range(columns + 1)]
            y_edges = [i * (sheet.height // rows) for i in range(rows + 1)]
            cell_widths = [sheet.width // columns] * columns
            cell_heights = [sheet.height // rows] * rows
        cell = (cell_widths[0], cell_heights[0])
        order = source.get("order", "row_major")
        coords = [(x, y) for y in range(rows) for x in range(columns)]
        if order == "column_major":
            coords = [(x, y) for x in range(columns) for y in range(rows)]
        elif order != "row_major":
            raise ValueError(f"Unsupported grid order: {order}")
        frames = [sheet.crop((x_edges[x], y_edges[y], x_edges[x + 1], y_edges[y + 1])) for x, y in coords]
        if config.get("normalization"):
            frames = [normalize_frame(frame, expected_size, config["normalization"]) for frame in frames]
        elif cell != expected_size:
            raise ValueError(f"Grid cell is {cell}, configured frame size is {expected_size}; provide normalization settings")
        paths = [path]
        source_records.append(digest_record(path, root, sheet) | {"grid": {"columns": columns, "rows": rows, "cell_widths_px": cell_widths, "cell_heights_px": cell_heights, "column_edges_px": x_edges, "row_edges_px": y_edges, "order": order}, "normalization": config.get("normalization")})
    elif source["type"] == "regions":
        path = (root / source["file"]).resolve()
        sheet = load_rgba_png(path)
        regions = [list(map(int, box)) for box in source["regions"]]
        if not regions:
            raise ValueError("Region list is empty")
        for box in regions:
            if len(box) != 4 or box[0] < 0 or box[1] < 0 or box[2] > sheet.width or box[3] > sheet.height or box[2] <= box[0] or box[3] <= box[1]:
                raise ValueError(f"Invalid source region: {box}")
        frames = [sheet.crop(tuple(box)) for box in regions]
        if config.get("normalization"):
            frames = [normalize_frame(frame, expected_size, config["normalization"]) for frame in frames]
        elif any(frame.size != expected_size for frame in frames):
            raise ValueError("Every source region must match frame_size_px or configure normalization")
        paths = [path]
        source_records.append(digest_record(path, root, sheet) | {"regions_xyxy": regions, "normalization": config.get("normalization")})
    else:
        raise ValueError(f"Unsupported source type: {source['type']}")

    offsets = config.get("frame_offsets_px")
    if offsets is not None:
        if len(offsets) != len(frames):
            raise ValueError("frame_offsets_px must contain one [x,y] offset per frame")
        frames = [shift_frame(frame, tuple(offset)) for frame, offset in zip(frames, offsets)]

    if len(frames) != int(config["expected_frames"]):
        raise ValueError(f"Expected {config['expected_frames']} frames, found {len(frames)}")
    out = config["outputs"]
    character_subdir = out.get("processed_character_subdir", character).format(character=character)
    animation_subdir = out.get("processed_animation_subdir", animation).format(character=character, animation=animation)
    processed = root / out["processed_frames"] / character_subdir / animation_subdir
    sheet_path = root / out["spritesheets"] / character / f"{character}_{animation}.png"
    contact_path = root / out["contact_sheets"] / character / f"{character}_{animation}_contact.png"
    gif_path = (root / out["preview_parent"]).resolve() / character / f"{animation}.gif"
    manifest_path = root / out["manifests"] / f"{character}_{animation}.json"
    report_path = root / out["reports"] / f"{character}_{animation}_validation.md"
    frame_paths = [processed / f"{character}_{animation}_{i:02d}.png" for i in range(1, len(frames) + 1)]
    stale_frames = sorted(processed.glob(f"{character}_{animation}_*.png")) if processed.exists() else []
    output_paths = list(dict.fromkeys(frame_paths + stale_frames + [sheet_path, contact_path, gif_path, manifest_path, report_path]))
    collisions = [p for p in output_paths if p.exists()]
    backup = None
    if collisions:
        if not replace:
            raise FileExistsError("Refusing to overwrite generated files; rerun with --replace to create a verified backup: " + ", ".join(map(str, collisions)))
        backup = backup_existing(output_paths, root / out["backups"] / character / animation, root)

    for path in output_paths:
        path.parent.mkdir(parents=True, exist_ok=True)
    for destination, frame in zip(frame_paths, frames):
        frame.save(destination, format="PNG", optimize=False)
    sheet = Image.new("RGBA", (frame_w * len(frames), frame_h), (0, 0, 0, 0))
    for i, frame in enumerate(frames):
        sheet.alpha_composite(frame, (i * frame_w, 0))
    sheet.save(sheet_path, format="PNG", optimize=False)
    create_contact_sheet(frames, int(config.get("contact_columns", 4)), int(config.get("preview_scale", 4)), 8).save(contact_path, format="PNG")
    gif_frames = [f.resize((frame_w * int(config.get("gif_scale", 4)), frame_h * int(config.get("gif_scale", 4))), Image.Resampling.NEAREST) for f in frames]
    gif_frames[0].save(gif_path, save_all=True, append_images=gif_frames[1:], duration=int(config.get("frame_duration_ms", 110)), loop=0, disposal=2, optimize=False)

    alignment = {"grid_sheet": "explicit verified grid", "regions": "explicit verified source regions", "frames": "individual frames; grid not applicable"}[source["type"]]
    checks = {"format": "PNG", "mode": "RGBA", "alpha": "present", "frame_size_px": list(expected_size), "frame_count": len(frames), "grid_alignment": alignment, "source_unchanged": True}
    manifest = {"schema_version": 1, "status": "validated", "character_id": character, "kind": config["kind"], "animation": animation, "source": {"type": source["type"], "provenance": source.get("provenance", "unspecified"), "records": source_records}, "frame_offsets_px": offsets, "checks": checks, "outputs": {"processed_frames": [rel(p, root) for p in frame_paths], "spritesheet": rel(sheet_path, root), "contact_sheet": rel(contact_path, root), "gif_preview": str(gif_path), "validation_report": rel(report_path, root)}, "backup_created": str(backup) if backup else None}
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    report = [f"# Validation — {character}/{animation}", "", "**Résultat : VALIDÉ**", "", f"- Frames : {len(frames)} × {frame_w} × {frame_h} px", "- Source : PNG RGBA; canal alpha présent", f"- Type de source : `{source['type']}`", f"- Découpage : {alignment}", "- Sources originales modifiées : non", f"- GIF : `{gif_path}`", f"- Spritesheet : `{rel(sheet_path, root)}`", f"- Contact sheet : `{rel(contact_path, root)}`", f"- Manifest : `{rel(manifest_path, root)}`"]
    if backup:
        report.append(f"- Backup vérifié : `{backup}`")
    report_path.write_text("\n".join(report) + "\n")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path, help="Path to an animation JSON config")
    parser.add_argument("--replace", action="store_true", help="Back up existing generated outputs before replacement")
    args = parser.parse_args()
    try:
        result = run(args.config, args.replace)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
