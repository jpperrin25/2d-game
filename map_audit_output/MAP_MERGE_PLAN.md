# MAP MERGE PLAN

Generated: 2026-11-21T22:40:21.922543

## Strategy

1. Copy all main TMX maps from WORKTREE BACKUP to TARGET
2. Copy all tilesets (TSX + JSON) preserving directory structure
3. Copy all image assets referenced by TMX/TSX
4. Verify all dependencies resolve in TARGET
5. Update MapCatalog paths if needed

## Maps to Merge

| Source Map | Destination | Action |
|------------|-------------|--------|
| `assets/maps/Zone01_couloirs/C08_A08_A09/C08_A08_A09.tmx` | `assets/maps/Zone01_couloirs/C08_A08_A09/C08_A08_A09.tmx` | Copy |
| `assets/maps/Zone01_couloirs/C10_A08_A03/C10_A08_A03.tmx` | `assets/maps/Zone01_couloirs/C10_A08_A03/C10_A08_A03.tmx` | Copy |
| `assets/maps/Zone01_salle01/A01.tmx` | `assets/maps/Zone01_salle01/A01.tmx` | Copy |
| `assets/maps/Zone01_salle02/A02.tmx` | `assets/maps/Zone01_salle02/A02.tmx` | Copy |
| `assets/maps/Zone01_salle03/A03.tmx` | `assets/maps/Zone01_salle03/A03.tmx` | Copy |
| `assets/maps/Zone01_salle04/A04.tmx` | `assets/maps/Zone01_salle04/A04.tmx` | Copy |
| `assets/maps/Zone01_salle05/A05.tmx` | `assets/maps/Zone01_salle05/A05.tmx` | Copy |
| `assets/maps/Zone01_salle06/A06.tmx` | `assets/maps/Zone01_salle06/A06.tmx` | Copy |
| `assets/maps/Zone01_salle07/A07.tmx` | `assets/maps/Zone01_salle07/A07.tmx` | Copy |
| `assets/maps/Zone01_salle08/A08.tmx` | `assets/maps/Zone01_salle08/A08.tmx` | Copy |
| `assets/maps/Zone01_salle09/A09.tmx` | `assets/maps/Zone01_salle09/A09.tmx` | Copy |
| `assets/maps/Zone01_salle10/A10.tmx` | `assets/maps/Zone01_salle10/A10.tmx` | Copy |

## Tilesets to Merge

- `assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx`
- `assets/sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx`
- `assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx`
- `assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx`
- `assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx`
- `assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx`
- `assets/tilesets/production/Zone01/props/crate_standard_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/crate_standard_v001.tsx`
- `assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/debris_2x2_v001.tsx`
- `assets/tilesets/production/Zone01/props/debris_scrap_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/debris_scrap_16_v001.tsx`
- `assets/tilesets/production/Zone01/props/generator_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/generator_v001.tsx`
- `assets/tilesets/production/Zone01/props/pipe_elbow_module_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/pipe_elbow_module_v001.tsx`
- `assets/tilesets/production/Zone01/props/pipe_modules_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/pipe_modules_v001.tsx`
- `assets/tilesets/production/Zone01/props/pipe_straight_32x16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/pipe_straight_32x16_v001.tsx`
- `assets/tilesets/production/Zone01/props/pipe_t_junction_32_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/pipe_t_junction_32_v001.tsx`
- `assets/tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/a10_cavern_platform_lip_v001/a10_cavern_platform_lip_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/a10_cavern_platform_lip_v001/a10_cavern_platform_lip_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/grate_surface_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/grate_surface_16_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/terrain_core_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/wall_brace_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/wall_brace_16_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/wall_panel_single_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/wall_panel_single_16_v001.tsx`
- `assets/tilesets/production/Zone01/terrain/wall_vent_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/terrain/wall_vent_16_v001.tsx`
- `assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01/traversal/ladder_core_v001.tsx`
- `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx` -> `/home/cobras/2DGame_develop_worktree/assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx`
- `lwjgl3/build/resources/main/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/sprites/zone1/animations/doors/airlock_locked/airlock_locked_v001.tsx`
- `lwjgl3/build/resources/main/sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/sprites/zone1/animations/doors/airlock_opening/airlock_opening_4f_v001.tsx`
- `lwjgl3/build/resources/main/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/sprites/zone1/animations/elevators/elevator_platform_8x2_v001.tsx`
- `lwjgl3/build/resources/main/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.tsx`
- `lwjgl3/build/resources/main/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.tsx`
- `lwjgl3/build/resources/main/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/crate_standard_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/crate_standard_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/debris_2x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/debris_2x2_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/debris_scrap_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/debris_scrap_16_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/generator_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/generator_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_elbow_module_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_elbow_module_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_modules_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_modules_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_straight_32x16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_straight_32x16_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_t_junction_32_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/pipe_t_junction_32_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/a10_cavern_platform_lip_v001/a10_cavern_platform_lip_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/a10_cavern_platform_lip_v001/a10_cavern_platform_lip_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/floor_panel_2x2_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/floor_safety_panel_2x2_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/grate_surface_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/grate_surface_16_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/platform_lip_32x16_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/terrain_core_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/terrain_core_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/wall_brace_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/wall_brace_16_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/wall_panel_single_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/wall_panel_single_16_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/wall_vent_16_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/terrain/wall_vent_16_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01/traversal/ladder_core_v001.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01/traversal/ladder_core_v001.tsx`
- `lwjgl3/build/resources/main/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx` -> `/home/cobras/2DGame_develop_worktree/lwjgl3/build/resources/main/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.tsx`

## Dependencies Summary

- Total unique dependencies: 66
- Missing: 11
- Types: image, tileset, tsx_image

## Pre-Merge Fixes Required

- C08_A08_A09: No spawn anchors found
- C10_A08_A03: No spawn anchors found
- A01: Anchor 'PlayerSpawn_A01' missing anchor_id property
- A02: Door 'Platform_5_door_landing' missing destination/handoff
- A03: Door 'Platform_12_door_landing' missing destination/handoff
- A03: Door 'Platform_13_door_landing' missing destination/handoff
- A03: Door 'Platform_14_door_landing' missing destination/handoff
- A04: Door 'Platform_7_door_landing' missing destination/handoff
- A05: Door 'Platform_6_door_landing' missing destination/handoff
- A06: Door 'Platform_7_door_landing' missing destination/handoff
- A06: Door 'Platform_8_door_landing' missing destination/handoff
- A07: Door 'Platform_11_door_landing' missing destination/handoff
- A07: Door 'Platform_12_door_landing' missing destination/handoff
- A08: Door 'Platform_11_door_landing' missing destination/handoff

## Validation Checklist

- [ ] All TMX files copied
- [ ] All TSX files copied
- [ ] All referenced images copied
- [ ] No missing dependencies
- [ ] MapCatalog paths updated
- [ ] GameScreen loads maps correctly
- [ ] Collision detection works in all rooms
- [ ] Spawn anchors position correctly
- [ ] Transitions work between rooms
