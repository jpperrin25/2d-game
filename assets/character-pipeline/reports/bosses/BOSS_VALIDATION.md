# Canonical bosses — extraction report

**Result: PASS**

- Bosses: 3 canonical concepts.
- Animations: 20 rows.
- Extracted frames: 80 RGBA PNGs, four per animation.
- Per-animation spritesheets, contact sheets, GIF previews, manifests, and validation reports are present.
- Runtime integration and final art approval remain pending.

| Boss | Reward | Frame canvas | Animations | GIF preview folder |
|---|---|---:|---|---|
| Kérak, l’Aranéide-7 (`kerak_araignee7`) | Morph Ball | 256×256 | idle_guard, crawl, silk_snare, pounce, ball_roll, uncoil_stagger, death | `../previews/characters/bosses/kerak_araignee7/` |
| Aeralith, le Porte-Courant (`aeralith`) | Double saut | 256×256 | hover_idle, flight_reposition, wing_sweep, dive_attack, stagger_vulnerable, death | `../previews/characters/bosses/aeralith/` |
| L’Écho sans réponse (`echo_sans_reponse`) | Conclusion narrative / accès final | 320×320 | dormant_wake, phase1_pulse, phase1_sweep, phase_transition, phase2_beam, core_vulnerable, death | `../previews/characters/bosses/echo_sans_reponse/` |

## Gameplay and camera

- The current player render is 64×64 and logical viewport is 512×320.
- Kérak arena proposal: 768×384 world units; ball form uses a separate hitbox; victory grants Morph Ball.
- Aeralith arena proposal: 768×448; all attacks are escapable with single jump; victory grants double jump.
- The Echo arena proposal: 1024×640; dedicated zoom-out; core hurtbox is separate from appendages.
- Wall-breaking and cryogenic armor/protection bosses remain future design work.
