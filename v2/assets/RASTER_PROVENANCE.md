# ORPHEUS V2 — raster art provenance

Eight original visual assets generated on 1 January 2027 for Jean-Philippe Perrin's Néréide-7 personal 2D game, using the integrated image generation tool. Inspiration: the project's existing original creative direction (abandoned human research station progressively merged with an alien biological network). No existing game character, environment, ripped texture, music, logo, or third-party image was incorporated. No private school/user files are included in this art-only branch.

| Runtime candidate | Original canvas | Prepared canvas | Content |
|---|---:|---:|---|
| backgrounds/arrival.jpg | 1536×1024 | 1280×720 | abandoned survey station with cold steel, cyan windows and amber emergency lamps |
| backgrounds/organic.jpg | 2172×724 | 1280×720 | bioluminescent nacre cavern, membranes, distant drowned habitat |
| backgrounds/cryo.jpg | 1774×887 | 1280×720 | frozen cryostorage trench, research capsules, glacial violet-blue atmosphere |
| backgrounds/core.jpg | 1774×887 | 1280×720 | biomechanical network cathedral, dark plum/crimson energy |
| sprites/player.png | 1199×1312 | 128×128 RGBA | original graphite/ivory explorer, copper accents, cyan visor, side profile facing right |
| sprites/kerak.png | 1774×887 | 256×256 RGBA | nacreous armoured arachnid, multiple jointed legs |
| sprites/aeralith.png | 1752×897 | 256×256 RGBA | alien glass-wing current bearer with long segmented tail |
| sprites/echo.png | 1312×1199 | 256×256 RGBA | floating living apparatus, radial biomechanical structure |

Optimisation: backgrounds centre-cropped to 16:9, scaled and encoded JPEG quality 82; sprites trimmed from alpha bounds, scaled preserving aspect ratio with transparent padding, encoded PNG. Convert to WebP for engine paths without changing geometry; alpha sprites should use lossless WebP. The engine is expected to draw backgrounds decoratively beneath independently rendered terrain/collisions. These four sprite poses are initial assets, not complete animation atlases. Iskra/Basalte and ordinary enemy visual assets, full movement/combat animations, terrain tile atlas and production parallax layers are the next art pass; do not describe them as finished.

The prompts specify original high-end side-scrolling retro-modern atmospheric art, clear original silhouettes, no existing franchise copying, no text/UI/logos on the assets, and no playable geometry baked into backgrounds. All eight were reviewed for composition/alpha; new originals only.
