#!/usr/bin/env python3
"""Pack the generated ice-armor animation frames into one transparent master sheet."""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
VARIANT = ROOT / 'assets/sprites/player/ice_armor'
MANIFEST = VARIANT / 'ice_armor_manifest.json'
OUT = VARIANT / 'ice_armor_full_sheet.png'
META = VARIANT / 'ice_armor_full_sheet.json'


def main() -> None:
    if OUT.exists() or META.exists():
        raise FileExistsError('Refusing to overwrite existing master sheet or metadata')
    manifest = json.loads(MANIFEST.read_text())
    animations = manifest['animations']
    cell = 64
    columns = max(item['frame_count'] for item in animations.values())
    sheet = Image.new('RGBA', (columns * cell, len(animations) * cell), (0, 0, 0, 0))
    rows = []
    for row, (animation, item) in enumerate(animations.items()):
        for column, frame in enumerate(item['frames']):
            path = ROOT / frame['output']
            with Image.open(path) as im:
                if im.size != (cell, cell) or im.mode != 'RGBA':
                    raise RuntimeError(f'Invalid generated frame: {path}')
                sheet.alpha_composite(im, (column * cell, row * cell))
        rows.append({'animation': animation, 'row': row, 'frame_count': item['frame_count'], 'columns_used': item['frame_count']})
    sheet.save(OUT)
    meta = {
        'sheet': str(OUT.relative_to(ROOT)),
        'frame_size_px': [cell, cell],
        'columns': columns,
        'rows': rows,
        'sheet_size_px': list(sheet.size),
        'empty_cells': 'transparent padding after the final frame in each animation row',
    }
    META.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
    manifest['master_sheet'] = str(OUT.relative_to(ROOT))
    manifest['master_sheet_metadata'] = str(META.relative_to(ROOT))
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(f'Created {OUT.relative_to(ROOT)}: {sheet.width}x{sheet.height}px, {len(rows)} animation rows')

if __name__ == '__main__':
    main()
