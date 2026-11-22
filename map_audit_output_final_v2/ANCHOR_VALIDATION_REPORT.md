# ANCHOR VALIDATION REPORT

Generated: 2026-11-21T23:12:36.359177

## Summary

- ABSENTE: 1
- EXISTE_ET_UNIQUE: 16
- NON_APPLICABLE: 6

## Complete Anchor Inventory

### A01

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| PlayerSpawn_A01 | (none) | (none) | (128,260) 0x0 | - | - | False |
| A01_From_A02 | A01_From_A02 | (none) | (672,228) 32x32 | right | 260.0 | True |

### A02

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| A02_From_A01 | A02_From_A01 | (none) | (32,160) 32x32 | left | 192.0 | True |
| A02_From_A03 | A02_From_A03 | (none) | (320,112) 32x32 | right | 144.0 | True |

### A03

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| Elevator_C10_A03_Arrival | A03_C10_Arrival | SpawnAnchor | (688,80) 32x32 | - | - | False |
| Elevator_C10_A03_Board | A03_C10_Board | SpawnAnchor | (720,80) 32x32 | - | - | False |
| A03_From_A02 | A03_From_A02 | SpawnAnchor | (32,448) 32x32 | left | 480.0 | True |
| A03_From_A04 | A03_From_A04 | SpawnAnchor | (128,80) 32x32 | down | 112.0 | True |
| A03_From_A05 | A03_From_A05 | SpawnAnchor | (1216,448) 32x32 | right | 480.0 | True |

### A04

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| A04_From_A03 | A04_From_A03 | SpawnAnchor | (224,224) 32x32 | up | 256.0 | True |

### A05

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| A05_From_A03 | A05_From_A03 | SpawnAnchor | (32,256) 32x32 | left | 288.0 | True |
| A05_From_A06 | A05_From_A06 | SpawnAnchor | (960,160) 32x32 | right | 192.0 | True |

### A06

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| A06_From_A05 | A06_From_A05 | SpawnAnchor | (32,416) 32x32 | left | 448.0 | True |
| A06_From_A07 | A06_From_A07 | SpawnAnchor | (512,432) 32x32 | right | 464.0 | True |

### A07

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| A07_From_A06 | A07_From_A06 | SpawnAnchor | (32,368) 32x32 | left | 400.0 | True |
| A07_From_A08 | A07_From_A08 | SpawnAnchor | (960,368) 32x32 | right | 400.0 | True |

### A08

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| Elevator_A08_ArrivalAnchor | A08_ElevatorArrival | SpawnAnchor | (368,816) 32x32 | - | - | False |
| Elevator_A08_BoardAnchor | A08_ElevatorBoard | SpawnAnchor | (400,816) 32x32 | - | - | False |
| Elevator_C10_A08_Arrival | A08_C10_Arrival | SpawnAnchor | (80,816) 32x32 | - | - | False |
| Elevator_C10_A08_Board | A08_C10_Board | SpawnAnchor | (112,816) 32x32 | - | - | False |
| A08_From_A07 | A08_From_A07 | SpawnAnchor | (32,752) 32x32 | left | 784.0 | True |

### A09

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| Elevator_A09_ArrivalAnchor | A09_ElevatorArrival | SpawnAnchor | (352,304) 32x32 | - | - | False |
| Elevator_A09_BoardAnchor | A09_ElevatorBoard | SpawnAnchor | (384,304) 32x32 | - | - | False |
| A09_From_A10 | A09_From_A10 | SpawnAnchor | (1216,320) 32x32 | right | 352.0 | True |

### A10

| Name | anchor_id | Class | Position | Facing | support_y_px | support_checked |
|------|-----------|-------|----------|--------|--------------|-----------------|
| A10_ReturnSpawn_FromZoneB | A10_FromZoneB_Return | SpawnAnchor | (672,352) 32x64 | left | - | False |
| A10_From_A09 | A10_From_A09 | SpawnAnchor | (32,384) 32x32 | left | 416.0 | True |

## Issues by Type

### ABSENTE (Missing Anchors)

- **A10.Exit_2_right** -> ZONE B: `ZoneB_FromA10_CaveEntrance` not found

### DUPLIQUEE (Duplicate Anchors)


### MAUVAISE_CLASSE (Wrong Class)


### RETOUR_MANQUANT (Missing Return Anchor)


### POSITION_A_VERIFIER (Return Anchor Exists But No Reverse Transition)


### PlayerSpawn_A01 Special Check

- **Object**: PlayerSpawn_A01
- **anchor_id**: MISSING
- **Position**: (128.0, 260.0)
- **Class**: (none)
- **ISSUE**: Missing anchor_id property — MapCatalog.findAnchor() falls back to name match but anchor_id is more robust
