#!/usr/bin/env python3
"""Assemble existing attack animation frames into non-destructive atlas previews.

The output is a preview aid, not a replacement for source sheets. Every cell is
copied from an existing RGBA runtime frame without scaling or recoloring.
"""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/character-pipeline/previews/attack_atlases/v1'
# Existing animation folders, in intended sheet order. These are deliberately
# explicit: locomotion/damage animations must never be pulled in by a heuristic.
ROSTER = {
    'nacre_mite': ('enemies', ['attack']),
    'glasswing_drifter': ('enemies', ['attack']),
    'trench_siphon': ('enemies', ['attack']),
    'orpheus_sentinel': ('enemies', ['attack']),
    'nacre_weaver': ('enemies', ['web_attack', 'pounce']),
    'cryo_warden': ('enemies', ['beam_attack', 'slam']),
    'resonant_heart': ('enemies', ['pulse_attack', 'tendril_sweep']),
    'kerak_araignee7': ('bosses', ['silk_snare', 'ball_roll', 'pounce']),
    'aeralith': ('bosses', ['wing_sweep', 'dive_attack']),
    'echo_sans_reponse': ('bosses', ['phase1_sweep', 'phase1_pulse', 'phase2_beam']),
}


def frames_for(directory: Path) -> list[Path]:
    files = sorted(directory.glob('*.png'))
    if not files:
        raise RuntimeError(f'No frames found: {directory}')
    images = [Image.open(p) for p in files]
    try:
        sizes = {im.size for im in images}
        modes = {im.mode for im in images}
        if len(sizes) != 1 or modes != {'RGBA'}:
            raise RuntimeError(f'Expected uniform RGBA frames in {directory}; sizes={sizes}, modes={modes}')
        if len(files) != 4:
            raise RuntimeError(f'Expected the existing 4-frame animation in {directory}; found {len(files)}')
    finally:
        for im in images:
            im.close()
    return files


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    report = {'version': 1, 'method': 'copy existing RGBA frames; no rescale, recolor, or source edits', 'characters': []}
    for character, (kind, animations) in ROSTER.items():
        rows = []
        cell = None
        for animation in animations:
            folder = ROOT / 'assets/sprites' / kind / character / animation
            files = frames_for(folder)
            with Image.open(files[0]) as im:
                if cell is None:
                    cell = im.size
                elif im.size != cell:
                    raise RuntimeError(f'Canvas mismatch for {character}: {cell} vs {im.size} in {animation}')
            rows.append((animation, files))
        assert cell
        w, h = cell
        atlas = Image.new('RGBA', (w * 4, h * len(rows)), (0, 0, 0, 0))
        preview = Image.new('RGBA', (w * 4, (h + 24) * len(rows)), (24, 27, 34, 255))
        draw = ImageDraw.Draw(preview)
        placements = []
        for row_idx, (animation, files) in enumerate(rows):
            for col_idx, file in enumerate(files):
                with Image.open(file) as im:
                    atlas.alpha_composite(im, (col_idx * w, row_idx * h))
                    preview.alpha_composite(im, (col_idx * w, row_idx * (h + 24) + 24))
            draw.text((4, row_idx * (h + 24) + 5), animation, fill=(235, 238, 242, 255))
            placements.append({
                'animation': animation,
                'source_frames': [str(p.relative_to(ROOT)) for p in files],
                'row': row_idx,
                'columns': 4,
            })
        sheet_path = OUT / f'{character}_attack_atlas.png'
        preview_path = OUT / f'{character}_attack_contact.png'
        manifest_path = OUT / f'{character}_attack_atlas.json'
        for path in (sheet_path, preview_path, manifest_path):
            if path.exists():
                raise FileExistsError(f'Refusing to overwrite existing output: {path}')
        atlas.save(sheet_path)
        preview.save(preview_path)
        manifest = {
            'character': character,
            'category': kind,
            'frame_size_px': {'width': w, 'height': h},
            'columns': 4,
            'rows': len(rows),
            'sheet_size_px': {'width': w * 4, 'height': h * len(rows)},
            'atlas': str(sheet_path.relative_to(ROOT)),
            'contact_preview': str(preview_path.relative_to(ROOT)),
            'source_animations': placements,
            'notes': 'Existing frames grouped for review only. Planned new attack patterns are not synthesized or implied complete.',
        }
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
        report['characters'].append(manifest)
    (OUT / 'README.md').write_text(
        '# Attack atlas previews v1\n\n'
        'These are review atlases made from already extracted project frames. The transparent PNGs contain four existing frames per row, with no resizing, recoloring, or generated filler. Contact previews add animation labels. Each JSON file maps cells to the original frame paths. This is not yet the final attack-sheet intake: plans may contain additional patterns that still need visual production. Originals and runtime frames remain untouched.\n'
    )
    (OUT / 'index.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(f"Created {len(report['characters'])} atlases in {OUT}")
    for item in report['characters']:
        print(f"{item['character']}: {item['frame_size_px']['width']}x{item['frame_size_px']['height']}, {item['rows']} attack rows")

if __name__ == '__main__':
    main()
