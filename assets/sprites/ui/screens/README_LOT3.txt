ORPHEUS — NÉRÉIDE-7
LOT 3 — BUTTON ASSETS v001

12 individual PNG files. No sprite sheet is included.
Each file is a standalone button texture with a transparent exterior.

Button families:
- btn_new_game_* : primary cyan/amber action, with amber play marker
- btn_restart_*  : primary cyan/amber action, with amber play marker
- btn_quit_*     : subdued steel-blue secondary action
- btn_main_menu_*: subdued steel-blue secondary action

States:
- normal  : resting appearance
- hover   : intensified cyan highlights
- pressed : darker, visually inset appearance

Technical properties:
- PNG RGBA
- 1536 × 512 pixels per file
- 3:1 aspect ratio
- Same canvas dimensions and geometry across all 12 files
- Transparent exterior; no text
- Render labels dynamically in LibGDX

The four button families share one consistent frame language. Primary and
secondary actions differ in luminosity; primary actions include a small amber
play marker. The three states of each button preserve identical geometry.
