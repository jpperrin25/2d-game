#!/usr/bin/env python3
"""Build a non-destructive, palette-shifted ice armor from approved player frames.

Only warm armor hues are shifted. All source geometry, alpha, pixel positions,
frame counts, and 64x64 canvases are preserved exactly.
"""
from __future__ import annotations
import colorsys
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / 'assets/character-pipeline/plans/player_variants/ice_armor.json'
SOURCE_ROOT = ROOT / 'assets/sprites/player/normal'
OUTPUT_ROOT = ROOT / 'assets/sprites/player/ice_armor'
PREVIEW_ROOT = ROOT / 'assets/character-pipeline/previews/player_variants/ice_armor_v1'
FRAME_SIZE = (64, 64)


def warm_to_ice(pixel: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    r, g, b, a = pixel
    if a == 0:
        return pixel
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    deg, sat, val = h * 360, s * 255, v * 255
    # Change saturated red/orange/yellow shell pigments only; green visor,
    # existing blue metal, dark outlines, and neutral effects remain untouched.
    normalized_hue = deg - 360 if deg >= 350 else deg
    if -10 <= normalized_hue <= 56 and sat >= 48 and val >= 35:
        target_deg = 216 - max(0, normalized_hue) * (25 / 56)
        new_sat = sat
        if val >= 220:
            new_sat = max(65, int(sat * 0.72))
        nr, ng, nb = colorsys.hsv_to_rgb(target_deg / 360, new_sat / 255, val / 255)
        return round(nr * 255), round(ng * 255), round(nb * 255), a
    return pixel


def recolor(image: Image.Image) -> tuple[Image.Image, int]:
    src = image.convert('RGBA')
    src_pixels = list(src.getdata())
    out_pixels = []
    changed = 0
    for px in src_pixels:
        new = warm_to_ice(px)
        if new != px:
            changed += 1
        out_pixels.append(new)
    out = Image.new('RGBA', src.size)
    out.putdata(out_pixels)
    return out, changed


def main() -> None:
    plan = json.loads(PLAN.read_text())
    counts: dict[str, int] = plan['animation_frame_counts']
    # Validate the full input set and fail before writing anything if a source
    # is missing, has drifted from the contract, or an output already exists.
    source_sets: dict[str, list[Path]] = {}
    for animation, expected in counts.items():
        files = sorted(SOURCE_ROOT.joinpath(animation).glob(f'player_{animation}_*.png'))
        if len(files) != expected:
            raise RuntimeError(f'{animation}: expected {expected} frames, found {len(files)}')
        for file in files:
            with Image.open(file) as image:
                if image.size != FRAME_SIZE or image.mode != 'RGBA':
                    raise RuntimeError(f'{file}: expected 64x64 RGBA, got {image.size} {image.mode}')
        target_dir = OUTPUT_ROOT / animation
        expected_outputs = [target_dir / f'ice_armor_{animation}_{i:02}.png' for i in range(1, expected + 1)]
        if any(path.exists() for path in expected_outputs):
            raise FileExistsError(f'Refusing to overwrite existing generated frames in {target_dir}')
        source_sets[animation] = files
    if PREVIEW_ROOT.exists() and any(PREVIEW_ROOT.iterdir()):
        raise FileExistsError(f'Refusing to overwrite existing previews in {PREVIEW_ROOT}')

    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    PREVIEW_ROOT.mkdir(parents=True, exist_ok=True)
    manifest = {
        'name': 'ORPHEUS ice armor palette variant',
        'status': 'candidate_pending_visual_review',
        'method': 'Deterministic warm-hue shift; no resizing, pose edits, alpha changes, or frame synthesis.',
        'palette_rule': {'source_hue_degrees': '350..360 and 0..56', 'target_hue_degrees': '216..191', 'min_saturation': 48, 'min_value': 35, 'highlights': 'reduce saturation to 72% when value >= 220'},
        'frame_size_px': list(FRAME_SIZE),
        'animations': {},
    }
    contact_w = 64 * max(counts.values())
    label_h = 18
    contact = Image.new('RGBA', (contact_w, (64 + label_h) * len(counts)), (13, 25, 37, 255))
    draw = ImageDraw.Draw(contact)
    changed_total = 0
    for row, (animation, files) in enumerate(source_sets.items()):
        frame_records = []
        strip = Image.new('RGBA', (64 * len(files), 64), (0, 0, 0, 0))
        gif_frames = []
        for index, source in enumerate(files, start=1):
            with Image.open(source) as image:
                frame, changed = recolor(image)
            target = OUTPUT_ROOT / animation / f'ice_armor_{animation}_{index:02}.png'
            target.parent.mkdir(parents=True, exist_ok=True)
            frame.save(target)
            strip.alpha_composite(frame, ((index - 1) * 64, 0))
            gif_frames.append(frame.copy())
            contact.alpha_composite(frame, ((index - 1) * 64, row * (64 + label_h) + label_h))
            source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
            output_hash = hashlib.sha256(target.read_bytes()).hexdigest()
            frame_records.append({
                'source': str(source.relative_to(ROOT)),
                'source_sha256': source_hash,
                'output': str(target.relative_to(ROOT)),
                'output_sha256': output_hash,
                'warm_pixels_shifted': changed,
            })
            changed_total += changed
        draw.text((4, row * (64 + label_h) + 3), animation.upper(), fill=(195, 222, 238, 255))
        sheet = OUTPUT_ROOT / animation / f'ice_armor_{animation}_sheet.png'
        strip.save(sheet)
        gif_path = PREVIEW_ROOT / f'ice_armor_{animation}.gif'
        gif_frames[0].save(gif_path, save_all=True, append_images=gif_frames[1:], duration=110, loop=0, disposal=2, transparency=0)
        manifest['animations'][animation] = {'frame_count': len(files), 'sheet': str(sheet.relative_to(ROOT)), 'gif_preview': str(gif_path.relative_to(ROOT)), 'frames': frame_records}
    contact_path = PREVIEW_ROOT / 'ice_armor_contact_sheet.png'
    contact.save(contact_path)
    manifest['frame_count_total'] = sum(counts.values())
    manifest['warm_pixels_shifted_total'] = changed_total
    manifest['contact_sheet'] = str(contact_path.relative_to(ROOT))
    manifest_path = OUTPUT_ROOT / 'ice_armor_manifest.json'
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    (PREVIEW_ROOT / 'README.md').write_text(
        '# Ice armor palette variant — candidate v1\n\n'
        'This set uses the original player frames with only saturated warm armor hues shifted into glacier blue/cyan. Canvas, poses, frame counts, pixel positions, and alpha are preserved. Review the contact sheet and per-animation GIFs before gameplay integration. The concept PNG is only a palette reference. The base player remains untouched.\n'
    )
    print(f"Created {manifest['frame_count_total']} 64x64 RGBA frames across {len(counts)} animations.")
    print(f'Contact sheet: {contact_path.relative_to(ROOT)}')
    print(f'Manifest: {manifest_path.relative_to(ROOT)}')

if __name__ == '__main__':
    main()
