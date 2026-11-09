# Enemy extraction — validation report

**Result: PASS**

- Creatures: 7 (4 enemies, 2 minibosses, 1 boss).
- Animation rows: 38.
- Extracted frames: 152 PNG files, RGBA.
- Every animation has four frames.
- Outputs include per-animation spritesheets, contact sheets, GIF previews, JSON manifests, Markdown validation reports.
- Raw source sheets remain in `assets/character-pipeline/sources/enemies/`.
- All outputs remain candidates pending final art/gameplay approval.

| Character | Tier | Frame size | Animations | GIF preview folder |
|---|---|---:|---:|---|
| Nacre Mite (`nacre_mite`) | enemy | 64×64 | idle, move, attack, hurt, death | `../previews/characters/enemies/nacre_mite/` |
| Glasswing Drifter (`glasswing_drifter`) | enemy | 64×64 | idle, move, attack, hurt, death | `../previews/characters/enemies/glasswing_drifter/` |
| Trench Siphon (`trench_siphon`) | enemy | 64×64 | idle, move, attack, hurt, death | `../previews/characters/enemies/trench_siphon/` |
| ORPHEUS Sentinel (`orpheus_sentinel`) | enemy | 64×64 | idle, move, attack, hurt, death | `../previews/characters/enemies/orpheus_sentinel/` |
| Nacre Weaver (`nacre_weaver`) | miniboss | 128×128 | idle, move, web_attack, pounce, stagger, death | `../previews/characters/enemies/nacre_weaver/` |
| Cryo Warden (`cryo_warden`) | miniboss | 128×128 | idle, move, beam_attack, slam, phase_overload, death | `../previews/characters/enemies/cryo_warden/` |
| Resonant Heart (`resonant_heart`) | boss | 192×192 | idle, drift, pulse_attack, tendril_sweep, phase_vulnerability, death | `../previews/characters/enemies/resonant_heart/` |

## Special source corrections

- Glasswing Drifter extraction uses alpha threshold 160 to suppress the pale semi-transparent backdrop; original source is preserved.
- Resonant Heart uses layout-repaired source v2; v1 remains preserved. All six animations were regenerated with verified backups.
- Existing player and gameplay working files were not changed as part of enemy extraction.
