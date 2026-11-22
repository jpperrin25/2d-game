# FINAL NETWORK ANALYSIS

Generated: 2026-11-21T23:12:36.358436

## Current Connectivity Graph (All Transitions)

```
A01:
  ExitToA02 -> A02 (none) anchor=
  Exit_A02_Trigger -> A02 (room_map) anchor=A02_From_A01
A02:
  Exit_1_left -> A01 (room_map) anchor=A01_From_A02
  Exit_2_right -> A03 (room_map) anchor=A03_From_A02
A03:
  Exit_1_left -> A02 (room_map) anchor=A02_From_A03
  Exit_2_right -> A05 (room_map) anchor=A05_From_A03
  Exit_3_top -> A04 (room_map) anchor=A04_From_A03
  Exit_4_top -> A08 (elevator_station_transfer) anchor= [ELEVATOR]
A04:
  Exit_1_bottom -> A03 (room_map) anchor=A03_From_A04
  Exit_2_top -> ARCHIVE HAUTE (direct_room_handoff) anchor=
A05:
  Exit_1_left -> A03 (room_map) anchor=A03_From_A05
  Exit_2_right -> A06 (room_map) anchor=A06_From_A05
A06:
  Exit_1_left -> A05 (room_map) anchor=A05_From_A06
  Exit_2_right -> A07 (room_map) anchor=A07_From_A06
A07:
  Exit_1_left -> A06 (room_map) anchor=A06_From_A07
  Exit_2_right -> A08 (room_map) anchor=A08_From_A07
A08:
  Exit_1_left -> A07 (room_map) anchor=A07_From_A08
  Exit_2_top -> A09 (elevator_station_transfer) anchor= [ELEVATOR]
  Exit_3_bottom -> A03 (elevator_station_transfer) anchor= [ELEVATOR]
A09:
  Exit_1_bottom -> A08 (elevator_station_transfer) anchor= [ELEVATOR]
  Exit_2_right -> A10 (room_map) anchor=A10_From_A09
A10:
  Exit_1_left -> A09 (room_map) anchor=A09_From_A10
  Exit_2_right -> ZONE B (loading_room_transition) anchor=ZoneB_FromA10_CaveEntrance
```

## Connectivity Graph (Excluding C08/C10 Elevators)

```
A01:
  ExitToA02 -> A02 () anchor= requires=
  Exit_A02_Trigger -> A02 (room_map) anchor=A02_From_A01 requires=
A02:
  Exit_1_left -> A01 (room_map) anchor=A01_From_A02 requires=none
  Exit_2_right -> A03 (room_map) anchor=A03_From_A02 requires=none
A03:
  Exit_1_left -> A02 (room_map) anchor=A02_From_A03 requires=none
  Exit_2_right -> A05 (room_map) anchor=A05_From_A03 requires=none
  Exit_3_top -> A04 (room_map) anchor=A04_From_A03 requires=none
A04:
  Exit_1_bottom -> A03 (room_map) anchor=A03_From_A04 requires=none
  Exit_2_top -> ARCHIVE HAUTE (direct_room_handoff) anchor= requires=none
A05:
  Exit_1_left -> A03 (room_map) anchor=A03_From_A05 requires=none
  Exit_2_right -> A06 (room_map) anchor=A06_From_A05 requires=none
A06:
  Exit_1_left -> A05 (room_map) anchor=A05_From_A06 requires=none
  Exit_2_right -> A07 (room_map) anchor=A07_From_A06 requires=none
A07:
  Exit_1_left -> A06 (room_map) anchor=A06_From_A07 requires=none
  Exit_2_right -> A08 (room_map) anchor=A08_From_A07 requires=elevator_power
A08:
  Exit_1_left -> A07 (room_map) anchor=A07_From_A08 requires=none
A09:
  Exit_2_right -> A10 (room_map) anchor=A10_From_A09 requires=none
A10:
  Exit_1_left -> A09 (room_map) anchor=A09_From_A10 requires=none
  Exit_2_right -> ZONE B (loading_room_transition) anchor=ZoneB_FromA10_CaveEntrance requires=none
```

## Reachability from A01 (No Elevators)

**Reachable**: A01, A02, A03, A04, A05, A06, A07, A08, ARCHIVE HAUTE
**Unreachable**: A09, A10, ZONE B

## Isolated Groups (No Elevators)

Group 1: A01, A02, A03, A04, A05, A06, A07, A08, ARCHIVE HAUTE
Group 2: A09, A10, ZONE B

## A04 ARCHIVE HAUTE Analysis

- **exit_name**: Exit_2_top
- **destination**: ARCHIVE HAUTE
- **handoff**: direct_room_handoff
- **arrival_anchor**: 
- **return_spawn_anchor**: 
- **requires**: none
- **connector_id**: 
- **position**: (288.0, 0.0) 32.0x80.0
- **analysis**: Destination 'ARCHIVE HAUTE' does not match any known room_id. handoff='direct_room_handoff' not handled by MAIN (only room_map, elevator_station_transfer, corridor_map, loading_room_transition). Likely incomplete/placeholder.

## Required Direct Connections (Post-Elevator Removal)

| Source | Destination | Reason | Status |
|--------|-------------|--------|--------|
| A03 | A08 | Was via C10 elevator | À_CRÉER (optionnel, parcours via A05-A06-A07 existe) |
| A08 | A09 | Was via C08 elevator | À_CRÉER (requis pour continuité) |
| A04 | ARCHIVE HAUTE | Destination inconnue | À_CLARIFIER |

## Anchor Validation Summary

- ABSENTE: 1
- EXISTE_ET_UNIQUE: 16
- NON_APPLICABLE: 6

## Anchor Issues Detail

| Source | Exit | Arrival Anchor | Dest | Status | Notes |
|--------|------|----------------|------|--------|-------|
| A01 | ExitToA02 | (empty) | A02 | NON_APPLICABLE | No arrival_anchor specified |
| A03 | Exit_4_top | (empty) | A08 | NON_APPLICABLE | No arrival_anchor specified |
| A04 | Exit_2_top | (empty) | ARCHIVE HAUTE | NON_APPLICABLE | No arrival_anchor specified |
| A08 | Exit_2_top | (empty) | A09 | NON_APPLICABLE | No arrival_anchor specified |
| A08 | Exit_3_bottom | (empty) | A03 | NON_APPLICABLE | No arrival_anchor specified |
| A09 | Exit_1_bottom | (empty) | A08 | NON_APPLICABLE | No arrival_anchor specified |
| A10 | Exit_2_right | ZoneB_FromA10_CaveEntrance | ZONE B | ABSENTE | Destination map ZONE B not found in loaded maps |
