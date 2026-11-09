# ORPHEUS player animation intake — current scope

Source board: `assets/sprites/player/Metroid-Style Pixel Art Spritesheet.png`. The board is a labeled presentation image with nonuniform panels and partial-alpha background. Extraction uses manually verified per-frame regions, an alpha threshold of 160, nearest-neighbor scaling, and deterministic 64 × 64 RGBA outputs. The original board is never edited.

## Included

| Animation | Frames | Source / construction |
|---|---:|---|
| Aim up | 6 | AIM UP panel |
| Aim down | 6 | AIM DOWN panel |
| Land | 5 | LAND panel, panel edge trimmed |
| Shoot | 8 | SHOOT panel |
| Shoot while moving | 6 | SHOOT WHILE MOVING panel |
| Crouch | 5 | CROUCH panel, panel edge trimmed |
| Interact | 6 | Player poses only; terminal and door art stays separate |
| Morph | 4 | MORPH BALL panel; play forward to enter, reverse to exit; final flare omitted |
| Morph roll | 5 | MORPH BALL ROLL panel, ground shadow omitted |
| Morph jump | 8 | Morph roll poses with a single recorded vertical arc |
| Morph double jump | 10 | Morph roll poses with two recorded vertical arcs |
| Double jump | 8 | Supplied JUMP poses plus the airborne kick pose in EXTRA, at a fixed scale |

The presentation board's BOMB panel is explicitly excluded. Wall breaking, fire armor, special weapons, and the other unrequested actions are also out of this pass. The existing `idle`, `walk`, `run`, and `jump` sets are replaced from manually verified regions on this same board so their orange/gold armor, dark contour, and green visor match the new actions. A palette-aligned `fall` set is also extracted from the FALL panel. Existing frames and generated previews are moved to timestamped, SHA-256-verified backups before replacement; excess old frames are backed up too. Runtime animation counts are updated, and descending motion selects `FALL` while rising selects `JUMP`.

Each animation config records exact source regions and normalization; the output includes numbered frames, a horizontal spritesheet, contact sheet, GIF in `../previews/characters/player/`, a JSON manifest and a validation report. Existing output collisions stop by default; deliberate replacement creates a timestamped, hash-verified backup.

## Progression hook

`GameProgress.onSpiderDefeated()` records the spider defeat and unlocks the Morph Ball. The eventual spider boss defeat handler must call this method. `unlockDoubleJump()` is separate so the later skill pickup can unlock the double-jump frames. There is no spider boss defeat event in the current source yet, so the hook is prepared but not connected to gameplay. Player input/state integration remains a separate step after reviewing the new frames.
