# ORPHEUS UI sprite atlases v1

Generated pixel atlases are RGBA PNGs with editable SVG sources and JSON manifests. HUD atlases cover health, stamina, ice armor, charged plasma, the plasma/missile icons and missile digits 0–4. The minimap atlas contains 10 room/door/marker tiles.

The stamina states include locked, ready, depletion and regeneration display. Stamina recovers passively at the code-configured `staminaRegenPerSecond` rate; no terminal refills it. The plasma meter stays hidden until its keyed terminal unlocks the charged shot, then displays shot buildup. Missile system unlock and current ammo count remain separate; the planned capacity is four.

These are production-ready source assets, not a finished in-game HUD: layout, binding to gameplay values, accessibility/readability at target window sizes, health segmentation and final minimap composition still need integration in LibGDX.
