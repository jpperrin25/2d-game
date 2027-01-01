# ORPHEUS V2 — Player movement poses

Eight original distinct poses were generated with the previously created original expedition specialist as the sole visual character reference. Armor materials, helmet/visor, backpack and teal arm tool were preserved. No commercial game assets or external sprite source were used.

Source transparent grid: 1774 × 887 px, 4 columns × 2 rows. Cropped alpha silhouettes were downsampled consistently, individually centered around the upper torso (x ≈ 65), and normalized to 128 × 128 px RGBA. The ground contact is at y=121; airborne frames deliberately raise the feet. All outputs were decoded and checked for transparent margins and valid nonempty alpha.

| Sprite | Pose | Ground / bottom y | Alpha bbox |
| --- | --- | ---: | --- |
| `player_run_01.png` | run — contact | 121 | 9, 6, 105, 121 |
| `player_run_02.png` | run — passing | 121 | 36, 9, 102, 121 |
| `player_run_03.png` | run — airborne stride | 112 | 10, 6, 110, 112 |
| `player_run_04.png` | run — opposite contact | 121 | 14, 9, 103, 121 |
| `player_run_05.png` | run — opposite passing | 121 | 31, 12, 101, 121 |
| `player_run_06.png` | run — opposite airborne stride | 112 | 6, 9, 103, 112 |
| `player_jump.png` | jump | 104 | 27, 6, 107, 104 |
| `player_land.png` | landing crouch | 121 | 22, 34, 110, 121 |

Recommended integration: `player_run_01` to `player_run_06` form a six-frame run loop; `player_jump` is an airborne pose; `player_land` is a short landing crouch; `player.png` is the established idle pose. These are individually authored visual poses, not interpolated/repeated idle frames. Additional combat, morph, injury and cinematic movement frames may be authored separately. The game may transcode the PNGs to equivalent lossless WebP.
