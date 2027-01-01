# Exploration and atmosphere Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: use superpowers:subagent-driven-development or superpowers:executing-plans.

**Goal:** Add readable 2D depth, an original hero, traversal mechanics, radar and narrative UI without losing the alpha campaign.
**Architecture:** Engine/gameplay and visual assets each have an isolated branch; root integrates public interfaces and HUD. Godot 4.8 Compatibility, original assets, JSON rooms and GDScript.
**Spec:** docs/superpowers/specs/2027-01-01-exploration-and-atmosphere-design.md

- [x] Gameplay: author routes, ladders, hook and tests, preserve saves and doors. Run tools/test.sh in separate worktree.
- [x] Art: coherent sprite poses, reusable SceneDepth per biome, test assets and import.
- [x] Radar: `RoomRadar.setup(data, progress, room_id)` and `set_player_position(world_pos)`; projection must map large or tall rooms within the dial, hidden secret doors stay hidden. Test in scripts/test_exploration_ui.gd before implementation.
- [x] Narrative: `EnvironmentalStory.hint(room_id)` and `mark(room_id)`; authored clues every existing room, added biome falls back safely, do not reveal ending before D rooms.
- [x] Menu: `ExpeditionScreenDecor.configure(mode, accent)`, menu/pause/death themes; visible labels, keyboard focus, no input interception, no game state changes.
- [ ] Integrate after both branches; update screen capture test; validate old and new scenarios, prepare real captures, version and push personal feature only.
