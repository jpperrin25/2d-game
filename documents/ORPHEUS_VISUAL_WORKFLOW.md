# ORPHEUS visual production workflow

## Workspace and project

This chat is the visual production workspace for ORPHEUS environment and map assets, reference-board extraction, preparation for Tiled/LibGDX, and verified backup/copying into the local game project.

- Project: `/home/cobras/pré-msc jean-philippe perrin/2D Game/MyFirstLibGDXGame_SYNC`
- Original boards: `/home/cobras/pré-msc jean-philippe perrin/2D Game/map/Zone01_salle01`
- Tiled map: `assets/maps/Zone01_salle01/A01.tmx` (32 × 20 tiles, 16 × 16 px)
- Approved player sprites: `assets/sprites/player/normal/<animation>/` (normal state, individual 64 × 64 RGBA PNGs); ice armor is separate under `assets/sprites/player/ice_armor/`
- Existing Lot 1 source copy: `assets/tilesets/source/Orpheus Industrial Metroidvania Tileset.png`
- Immutable reference copies: `assets/visuals/references/`

## Reference boards (copied unchanged)

| Board | Project copy | Pixel size / mode |
|---|---|---|
| Lot 1 industrial tileset | `assets/visuals/references/lot_01_industrial_tileset.png` | 1536 × 1024, RGBA |
| Lot 2 parallax backgrounds | `assets/visuals/references/lot_02_parallax_backgrounds.png` | 1536 × 1024, RGBA |
| Lot 3 objects and machines | `assets/visuals/references/lot_03_interactive_objects_machines.png` | 1536 × 1024, RGB |
| Lot 4 foreground and immersion | `assets/visuals/references/lot_04_foreground_immersion.png` | 1536 × 1024, RGB |
| Zone A / A01 blueprint | `assets/visuals/references/zone_a_a01_blueprint.png` | 1536 × 1024, RGBA |

SHA-256 was checked after copying each board. Originals remain in the `map/Zone01_salle01` source folder. Re-uploading is unnecessary while these originals remain available there.

## Production rules

1. Never edit or replace a reference board. Extracted and cleaned assets go in separate production folders, initially under `assets/tilesets/production/` for tile sheets and `assets/visuals/production/` for non-tileset visual assets.
2. Before replacing any existing file, make a timestamped backup and verify it. Do not overwrite approved player sprites. Character generation stays paused until the user explicitly says **“feu perso”**.
3. Before calling an asset ready, verify image dimensions, PNG color mode and alpha channel, transparency bounds, pixel scale, tile-grid alignment, sheet consistency, and any Tiled margins/spacing. A presentation board is not automatically a runtime atlas, even when its design mentions a 16 × 16 grid.
4. For each deliverable, record its exact path, dimensions, mode, grid assumptions, source reference, and whether it is ready for Tiled/LibGDX. Copy into the project only after that review; verify the copied file against the approved production file.
5. Ask before ambiguous extractions, changes to approved assets, or destructive replacements.

## First focus: A01 environment

Start with the Zone A/A01 blueprint and Lot 1 environment pieces. The existing `A01.tmx` is a blank 32 × 20 map at 16 × 16 px per tile. Lot 1 is a 1536 × 1024 RGBA presentation board; despite its stated 16 × 16 design grid, it includes presentation content and must be selectively extracted and assembled into a clean atlas before use as a Tiled tileset. Keep environment work separate from the player sprite folders.


## Échelle A01 / Zone 1

- Grille Tiled : 32 × 20 cellules de 16 × 16 px = 512 × 320 px.
- Vue logique LibGDX : 512 × 320; fenêtre bureau : 1024 × 640 (échelle 2×), avec `FitViewport`.
- La carte A01 est vierge tant que l’atlas extrait n’a pas été nettoyé et validé.
