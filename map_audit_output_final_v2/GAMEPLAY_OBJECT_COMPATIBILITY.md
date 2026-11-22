# GAMEPLAY OBJECT COMPATIBILITY

Generated: 2026-11-21T23:12:36.360057

## Object Classification

| Object Type | Count | Maps | Tiled Classes | Properties | MAIN Supported | MAIN Class | MAIN Method | Verdict |
|-------------|-------|------|---------------|------------|----------------|------------|-------------|---------|
| AbilityGate | 5 | A02, A03, A06, A09, A10 | , AbilityGate | available_after_upgrade, class, main_route, no_starting_ability_required, optional, requires, route_name | YES | GameScreen | enterOverlappingTransition (requires check) | FUNCTIONAL |
| AnimatedAirlock | 20 | A02, A03, A04, A05, A06, A07, A08, A09, A10 | , AnimatedAirlock | class, connector_id, destination, opens_automatically, requires | NO | Unknown | Unknown | NOT_SUPPORTED |
| AnimatedSteamVent | 3 | A05, A06, A07 | AnimatedSteamVent | class, collision | NO | Unknown | Unknown | NOT_SUPPORTED |
| CollectibleMarker | 1 | A02 |  | action, description, requires, sets_flag | NO | Unknown | Unknown | NOT_SUPPORTED |
| DecorTerminal | 1 | A04 | DecorTerminal | class | NO | Unknown | Unknown | NOT_SUPPORTED |
| Door | 1 | A01 |  | destination, state | NO | Unknown | Unknown | NOT_SUPPORTED |
| DropChute | 13 | A03, A04, A05, A06, A07, A08, A09, A10 | DropChute | class, destination, one_way | NO | Unknown | Unknown | NOT_SUPPORTED |
| Effect | 2 | A01 |  | fps, loop, trigger | NO | Unknown | Unknown | NOT_SUPPORTED |
| ElevatorPlatform | 4 | A03, A08, A09 | ElevatorPlatform | class | NO | None | Not in MAIN | NOT_SUPPORTED |
| ElevatorShaftReference | 4 | C08_A08_A09, C10_A08_A03 | ElevatorShaftReference | arrival_anchor_in_room, boarding_anchor_in_room, call_panel_in_room, class, connector_id, handoff, requires, room | NO | Unknown | Unknown | NOT_SUPPORTED |
| ElevatorStation | 4 | A03, A08, A09 | ElevatorStation | arrival_anchor, boarding_anchor, class, destination, interaction, requires, role, route, station_id | NO | None | Only 'activate_elevator_network' in GameScreen | NOT_SUPPORTED |
| ElevatorTransferReference | 2 | C08_A08_A09, C10_A08_A03 | ElevatorTransferReference | arrival_anchor_at_bottom, arrival_anchor_at_top, boarding_anchor_at_bottom, boarding_anchor_at_top, call_panel_at_bottom, call_panel_at_top, class, contract, platform_at_bottom, platform_at_top | NO | Unknown | Unknown | NOT_SUPPORTED |
| Enemy | 2 | A05, A09 |  | damage, health, patrol_left, patrol_right, patrol_speed | NO | None | Not in current MAIN | NOT_SUPPORTED |
| ForegroundDebris | 3 | A10 | ForegroundDebris | class, collision | NO | Unknown | Unknown | NOT_SUPPORTED |
| GameplayMarker | 13 | A02, A03, A04, A05, A06, A07, A08, A09, A10 | , GameplayMarker | class, label, marker_type | NO | Unknown | Unknown | NOT_SUPPORTED |
| Interaction | 2 | A07 | Interaction | action, animation_ice, animation_normal, class, ice_animation, normal_animation, requires, sets_flag, visual_asset | NO | Unknown | Unknown | NOT_SUPPORTED |
| Interactive | 1 | A01 |  | animation, archive_id, interaction | NO | Unknown | Unknown | NOT_SUPPORTED |
| InteractiveTerminal | 1 | A07 | InteractiveTerminal | action, class, requires, sets_flag | YES | GameScreen | activateNearbyTerminals (archive_terminal) | FUNCTIONAL |
| IntroActor | 1 | A01 |  | frames, one_shot, trigger | NO | Unknown | Unknown | NOT_SUPPORTED |
| Ladder | 20 | A02, A03, A04, A05, A06, A07, A08, A09, A10 | , Ladder | class, label, player_armor, system | NO | None | Not in MAIN (tileset exists but no code) | NOT_SUPPORTED |
| Machine | 1 | A07 | Machine | class | NO | Unknown | Unknown | NOT_SUPPORTED |
| OneWayMovingPlatform | 4 | A03, A08, A09 | OneWayMovingPlatform | class, collision, follows_object | NO | None | Not in MAIN | NOT_SUPPORTED |
| OneWayPlatform | 75 | A02, A03, A04, A05, A06, A07, A08, A09, A10 | , OneWayPlatform | class, collision, platform_kind | NO | None | Not handled by CollisionManager | VISUAL_ONLY |
| PipeModule | 6 | A03, A06, A07, A08 | PipeModule | class, collision | NO | Unknown | Unknown | NOT_SUPPORTED |
| Platform | 2 | A01 |  | collision | NO | Unknown | Unknown | NOT_SUPPORTED |
| PlatformTrim | 283 | A02, A03, A04, A05, A06, A07, A08, A09, A10 | , PlatformTrim | class, visual_only | NO | Unknown | Unknown | NOT_SUPPORTED |
| Prop | 3 | A01 |  | solid, state | NO | Unknown | Unknown | NOT_SUPPORTED |
| RoomTransition | 22 | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10 | , RoomTransition | arrival_anchor, class, connector_id, connector_map, destination, fade, handoff, loading_ui, requires, return_spawn_anchor | YES | GameScreen | enterOverlappingTransition | FUNCTIONAL |
| Solid | 32 | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, C08_A08_A09, C10_A08_A03 | , Solid | class, collision, source | NO | Unknown | Unknown | NOT_SUPPORTED |
| SolidProp | 5 | A01, A09 | , SolidProp | class, collision, source_object | NO | Unknown | Unknown | NOT_SUPPORTED |
| Spawn | 1 | A01 |  |  | YES | MapCatalog | findAnchor (fallback to name) | FUNCTIONAL |
| SpawnAnchor | 25 | A01, A02, A03, A04, A05, A06, A07, A08, A09, A10 | , SpawnAnchor | anchor_id, arrival_from, class, description, facing, role, route, source_connector, support_checked, support_y_px | YES | MapCatalog | findAnchor | FUNCTIONAL |

## Detailed Analysis

### Fully Functional (MAIN Supported)

#### AbilityGate

- **Maps**: A02, A03, A06, A09, A10
- **Tiled Class**: , AbilityGate
- **Properties Used**: available_after_upgrade, class, main_route, no_starting_ability_required, optional, requires, route_name
- **MAIN Handler**: GameScreen.enterOverlappingTransition (requires check)
- **Behavior**: Fully implemented in MAIN

#### InteractiveTerminal

- **Maps**: A07
- **Tiled Class**: InteractiveTerminal
- **Properties Used**: action, class, requires, sets_flag
- **MAIN Handler**: GameScreen.activateNearbyTerminals (archive_terminal)
- **Behavior**: Fully implemented in MAIN

#### RoomTransition

- **Maps**: A01, A02, A03, A04, A05, A06, A07, A08, A09, A10
- **Tiled Class**: , RoomTransition
- **Properties Used**: arrival_anchor, class, connector_id, connector_map, destination, fade, handoff, loading_ui, requires, return_spawn_anchor, room_map, transition, transition_visual, trigger
- **MAIN Handler**: GameScreen.enterOverlappingTransition
- **Behavior**: Fully implemented in MAIN

#### Spawn

- **Maps**: A01
- **Tiled Class**: 
- **Properties Used**: 
- **MAIN Handler**: MapCatalog.findAnchor (fallback to name)
- **Behavior**: Fully implemented in MAIN

#### SpawnAnchor

- **Maps**: A01, A02, A03, A04, A05, A06, A07, A08, A09, A10
- **Tiled Class**: , SpawnAnchor
- **Properties Used**: anchor_id, arrival_from, class, description, facing, role, route, source_connector, support_checked, support_y_px
- **MAIN Handler**: MapCatalog.findAnchor
- **Behavior**: Fully implemented in MAIN

### Visual Only (Rendered But No Gameplay Logic)

#### OneWayPlatform

- **Maps**: A02, A03, A04, A05, A06, A07, A08, A09, A10
- **Note**: Rendered by GameMapRenderer (tile objects) or GameScreen.drawAnimatedProps() but no collision/interaction logic

### Not Supported (No MAIN Code)

#### AnimatedAirlock

- **Maps**: A02, A03, A04, A05, A06, A07, A08, A09, A10
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### AnimatedSteamVent

- **Maps**: A05, A06, A07
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### CollectibleMarker

- **Maps**: A02
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### DecorTerminal

- **Maps**: A04
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Door

- **Maps**: A01
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### DropChute

- **Maps**: A03, A04, A05, A06, A07, A08, A09, A10
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Effect

- **Maps**: A01
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### ElevatorPlatform

- **Maps**: A03, A08, A09
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### ElevatorShaftReference

- **Maps**: C08_A08_A09, C10_A08_A03
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### ElevatorStation

- **Maps**: A03, A08, A09
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### ElevatorTransferReference

- **Maps**: C08_A08_A09, C10_A08_A03
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Enemy

- **Maps**: A05, A09
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### ForegroundDebris

- **Maps**: A10
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### GameplayMarker

- **Maps**: A02, A03, A04, A05, A06, A07, A08, A09, A10
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Interaction

- **Maps**: A07
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Interactive

- **Maps**: A01
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### IntroActor

- **Maps**: A01
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Ladder

- **Maps**: A02, A03, A04, A05, A06, A07, A08, A09, A10
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Machine

- **Maps**: A07
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### OneWayMovingPlatform

- **Maps**: A03, A08, A09
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### PipeModule

- **Maps**: A03, A06, A07, A08
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Platform

- **Maps**: A01
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### PlatformTrim

- **Maps**: A02, A03, A04, A05, A06, A07, A08, A09, A10
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Prop

- **Maps**: A01
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### Solid

- **Maps**: A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, C08_A08_A09, C10_A08_A03
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

#### SolidProp

- **Maps**: A01, A09
- **Note**: Objects exist in TMX but MAIN has no handling code
- **Action**: Will be inert in game. Remove or implement support.

