# ORPHEUS V2 — Enemy raster artwork

Created for this project on 1 January 2027: an original generated transparent 3×3 concept atlas (1292×1217) was split into nine independently usable alpha sprites. Each silhouette was cropped, centered, normalized to square RGBA, then encoded as PNG and decoded again for dimensions / alpha verification.

| Asset | Concept | Size | Source crop (x0,y0,x1,y1) |
|---|---|---:|---|
| `nacre_mite.png` | Compact pearlescent crawler | 128 × 128 | [0,0,400,360] |
| `glasswing_drifter.png` | Translucent luminous-wing organism | 128 × 128 | [400,0,835,360] |
| `trench_siphon.png` | Long tentacular deep-sea organism | 128 × 128 | [835,0,1292,360] |
| `orpheus_sentinel.png` | Autonomous marine station defense construct | 128 × 128 | [0,360,400,752] |
| `nacre_weaver.png` | Pearlescent arachnid-like thread spinner | 128 × 128 | [400,360,835,752] |
| `cryo_warden.png` | Cold-zone armored guardian | 128 × 128 | [835,360,1292,752] |
| `resonant_heart.png` | Organic crystalline resonator | 128 × 128 | [0,752,400,1217] |
| `iskra.png` | Electrical crystalline miniboss | 256 × 256 | [400,752,835,1217] |
| `basalte.png` | Massive volcanic armored miniboss | 256 × 256 | [835,752,1292,1217] |

These are individual original poses, not animated sheets. They do not reuse school project imagery, commercial game assets, nor external textures. They are intended as editable origin assets for project integration. The target runtime may transcode them to equivalent lossless WebP while preserving alpha. Additional directional poses, hand-authored movement frames, terrain atlases and multilayer parallax slicing remain separate production work.
