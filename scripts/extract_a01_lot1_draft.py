#!/usr/bin/env python3
"""Create a provisional 16x16 atlas from manually selected Lot 1 board crops.

This is an extraction experiment, not a Tiled-ready approved tileset.
"""
from collections import deque
from pathlib import Path
import hashlib, json
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets/visuals/references/lot_01_industrial_tileset.png"
OUT = ROOT / "assets/tilesets/production/Zone01_A01"
# Coordinates are x1,y1,x2,y2 in the 1536x1024 reference board.
CROPS = [
    ("floor_top_a", (12, 100, 60, 148)),
    ("floor_top_b", (62, 100, 110, 148)),
    ("floor_hazard", (12, 148, 60, 196)),
    ("wall_panel", (438, 100, 486, 148)),
    ("corner_transition_a", (786, 100, 834, 148)),
    ("corner_transition_b", (834, 100, 882, 148)),
]

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def remove_connected_board_background(crop):
    """Mark near-corner-color pixels connected to crop edges transparent."""
    src = crop.convert("RGB")
    pix = src.load(); w, h = src.size
    corners = [pix[1,1], pix[w-2,1], pix[1,h-2], pix[w-2,h-2]]
    key = min(corners, key=lambda c: sum(c))
    def matches(x, y):
        c = pix[x,y]
        return sum((c[i] - key[i]) ** 2 for i in range(3)) ** 0.5 < 42
    seen = set(); q = deque()
    for x in range(w):
        for y in (0, h-1):
            if matches(x,y) and (x,y) not in seen: seen.add((x,y)); q.append((x,y))
    for y in range(h):
        for x in (0, w-1):
            if matches(x,y) and (x,y) not in seen: seen.add((x,y)); q.append((x,y))
    while q:
        x,y = q.popleft()
        for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if 0 <= nx < w and 0 <= ny < h and (nx,ny) not in seen and matches(nx,ny):
                seen.add((nx,ny)); q.append((nx,ny))
    alpha = Image.new("L", (w,h), 255); ap = alpha.load()
    for x,y in seen: ap[x,y] = 0
    result = src.convert("RGBA"); result.putalpha(alpha)
    return result

def main():
    if not SOURCE.is_file(): raise SystemExit(f"Missing reference: {SOURCE}")
    if OUT.exists() and any(OUT.iterdir()): raise SystemExit(f"Refusing to overwrite non-empty output folder: {OUT}")
    OUT.mkdir(parents=True, exist_ok=True)
    source = Image.open(SOURCE).convert("RGBA")
    if source.size != (1536,1024): raise SystemExit(f"Unexpected source size: {source.size}")
    atlas = Image.new("RGBA", (16*len(CROPS),16), (0,0,0,0))
    records=[]
    for i,(name,box) in enumerate(CROPS):
        if box[0] < 0 or box[1] < 0 or box[2] > source.width or box[3] > source.height:
            raise SystemExit(f"Crop outside source: {name} {box}")
        tile = remove_connected_board_background(source.crop(box)).resize((16,16),Image.Resampling.LANCZOS)
        atlas.alpha_composite(tile,(i*16,0))
        records.append({"name":name,"crop_xyxy":list(box),"crop_size":[box[2]-box[0],box[3]-box[1]],"output_tile_px":[16,16],"resampling":"Lanczos","alpha":"near-background flood fill; inspect edges"})
    atlas_path = OUT / "lot1_a01_extraction_draft.png"
    atlas.save(atlas_path)
    preview = Image.new("RGBA",(atlas.width*8,16*8),(22,31,45,255))
    checker = Image.new("RGBA",preview.size,(22,31,45,255)); d=ImageDraw.Draw(checker)
    for y in range(0,preview.height,16):
        for x in range(0,preview.width,16):
            if (x//16+y//16)%2: d.rectangle((x,y,x+15,y+15),fill=(78,83,96,255))
    preview.alpha_composite(checker)
    preview.alpha_composite(atlas.resize(preview.size,Image.Resampling.NEAREST))
    preview.save(OUT / "lot1_a01_extraction_draft_preview.png")
    manifest={"status":"DRAFT — not approved for Tiled/LibGDX","source":str(SOURCE.relative_to(ROOT)),"source_sha256":digest(SOURCE),"atlas":atlas_path.name,"atlas_size_px":list(atlas.size),"tile_size_px":[16,16],"items":records,"caveat":"Presentation-board crops were background-keyed and reduced from 48x48 to 16x16. Inspect every tile; this is not a clean source atlas."}
    (OUT / "extraction_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print(f"Created {atlas_path} ({atlas.width}x{atlas.height} RGBA)")
    print(f"Preview: {OUT / 'lot1_a01_extraction_draft_preview.png'}")

if __name__ == "__main__": main()
