# ORPHEUS character asset pipeline

The pipeline keeps source art immutable and writes generated work into separate folders. Normal runtime frames live in `assets/sprites/player/normal/<animation>/`. The additional ice-armor state lives separately in `assets/sprites/player/ice_armor/<animation>/`. Generated frames, horizontal sheets, contact sheets, JSON manifests and validation reports live under `assets/character-pipeline/`. GIF previews live beside the project at `../previews/characters/<character>/<animation>.gif`.

## Requirements

- Python 3.10 or newer
- Pillow (`python3 -m pip install --user Pillow`, or the distribution package `python3-pil`)

## Run the verified example

From the repository root:

```bash
python3 scripts/orpheus_character_pipeline.py assets/character-pipeline/configs/player_idle.json
```

The config points at the four existing 64 × 64 RGBA `idle` frames. The pipeline validates PNG decoding, dimensions, RGBA/alpha, frame count and deterministic sequence names; records SHA-256 and opaque bounds; then creates processed copies, a horizontal spritesheet, contact sheet, GIF, manifest and Markdown report. Source frames are never changed. Existing generated output causes a safe stop. To deliberately regenerate, add `--replace`; generated files are moved into a timestamped backup and hash-checked first.

## Intake and source layouts

Copy new material into `assets/character-pipeline/sources/<character>/` only after recording provenance. Make a new JSON config from `configs/character_template.json`, set the character slug, animation, frame dimensions and count, then choose one source form:

- `frames`: an explicit ordered `files` list. The pipeline checks each PNG and its configured dimensions. Set `require_sequential_names` when source names must follow the declared prefix and two-digit sequence.
- `grid_sheet`: one PNG plus explicit row/column counts and row-major or column-major order. Uniform grids can be inferred only when image dimensions divide evenly. For rounded or uneven layouts, record every `column_edges_px` and `row_edges_px` boundary; adjacent cells may differ by at most one source pixel. No layout is guessed from a presentation board.
- `regions`: one source PNG plus an explicit list of verified `regions` rectangles in `[x1,y1,x2,y2]` pixel coordinates. Use this for labeled or non-uniform presentation boards; each rectangle is cropped and normalized independently.

For large concept sheets, optional `normalization` settings can remove low-alpha fringe, crop each cell to its visible content, fit it within a fixed box, preserve scale against a reference frame, or scale a whole source cell. The pipeline can place cropped content on a fixed baseline, make contour alpha binary, and optionally discard detached alpha islands. Optional `frame_offsets_px` provide a recorded transparent-canvas movement arc for derived jumps. Record thresholds, bounds, scale, offsets, anchor and resampling in the config. Normalization is opt-in; individual approved frames are copied without visual transformations by default.

Use the same outputs block as the example. The manifest records the source hashes, grid assumptions, checks, and exact generated paths. The registry at `assets/character-pipeline/character_registry.json` is the intake index; update it when a source or config is accepted. Keep untouched originals in `sources/` and never point an intake config at an output file.

## Current inspection notes

- `idle`, `walk`, `run`, and `jump` exist under `assets/sprites/player/normal/` as 64 × 64 RGBA PNG frames.
- The large player reference boards at `assets/sprites/player/` root have nonuniform dimensions and are not treated as verified animation grids.
- The legacy Fall frames were found only in sibling repositories, not in this SYNC project; the duplicate BACKUP copies have matching hashes and remain untouched. A new 8-frame Fall candidate is now generated from a retained transparent source sheet and normalized to the same 64 × 64 canvas as the other player animations. Review the contact sheet and GIF before treating it as approved art.
- The project GDD is present. Seven provisional enemy/miniboss/boss concepts and per-row extraction configs are staged under `assets/character-pipeline/sources/enemies/`; see `documents/ORPHEUS_ENEMY_ROSTER.md`. All 38 configured animation rows have now been extracted into 152 RGBA frames, with per-animation spritesheets, contact sheets, GIF previews, manifests, reports, and safe backups for regenerated outputs. Representative contact sheets were reviewed; final runtime approval and gameplay integration remain pending.


## Palette-aligned locomotion replacement

The idle, walk, run, jump, and fall sets are extracted from manually verified regions of the supplied player board. Since its brown backdrop is baked into the PNG, these configs remove edge-connected brown background pixels before nearest-neighbor normalization, while preserving the source image. Each replacement writes a timestamped backup and manifest before creating 64 × 64 RGBA frames, sheets, contact previews, and GIFs. Extra old numbered frames are included in the backup so obsolete tails cannot remain in runtime folders.


## Canonical boss assets

Three canonical boss concepts have been added: Kérak (Morph Ball), Aeralith (double jump), and L’Écho sans réponse (final). Their gameplay, arena, and size brief is in `documents/ORPHEUS_BOSS_DESIGN.md`; their 20 row configs extract 80 frames under `assets/sprites/bosses/<slug>/<animation>/`. Older Nacre Weaver, Cryo Warden, and Resonant Heart designs are retained as noncanonical enemy prototypes. Future wall-breaking and ice-armor/protection boss work is deliberately deferred.

## Planned attack, equipment, and HUD intake

The next production batch is planned in `assets/character-pipeline/plans/visual_asset_backlog.json`. It defines one dedicated attack sheet for each of the 10 roster entries, with per-pattern frame timelines and target runtime sizes. Source sheets belong under `assets/character-pipeline/sources/attacks/<slug>/`; extracted frames are kept under `assets/sprites/enemies/<slug>/attacks/<pattern>/`. Their extraction configs are intentionally deferred until supplied sheets have been inspected and their real cell boundaries verified.

The same backlog links the full player ice-armor variant and wall-breaker ability plans, plus separate HUD and minimap plans. Their source and runtime folders are prepared. No placeholder art was generated. See `documents/ORPHEUS_PLAYER_UI_ASSET_PLAN.md` for the visual contracts, open gameplay decisions, and production order.
