# Dimensioned CAD Specifications

![Dimensioned Drawing and Fill Detail](Fig3_Dimensioned_Drawing.png)

## 1. Overall Dimensions (from `cooling_tower_model.py`)

| Component | Dimensions (mm) | Notes |
|---|---|---|
| **Steel Frame (`Frame`)** | `900 (L) × 500 (W) × 1610 (H)` | `30 × 30 mm` mild-steel square tube |
| **Cold Water Basin** | `900 × 440 × 160` at `Z = 420–580` | `4 mm` wall, `60 mm` nominal water depth (`~30 kg`) |
| **Jute Stick Fill Envelope** | `300 (X) × 400 (Y) × 600 (Z)` | `X = 100–400`, `Y = -200..200`, `Z = 620–1220` |
| **Jute Stick Lattice** | `Ø10 mm` sticks, `30 mm` pitch | `20` crossed layers (`230` sticks, `79.0 m`, `91.4%` voidage, `34.5 m²/m³`) |
| **Inlet Louvres** | `9` blades (`90 × 400 × 4`), `-35°` tilt | `68 mm` vertical pitch at `X = 0–90 mm` |
| **Drift Eliminator** | `14` chevron blades (`80 mm` depth) | `X = 420–500 mm`, `29 mm` pitch, `3 mm` blade thickness |
| **Hot Water Distribution Basin** | `320 × 420 × 90` at `Z = 1240–1330` | `48` holes (`6 × 8` grid, `Ø6 mm`, `50 × 48.5 mm` pitch) |
| **Fan Stack & Axial Fan** | `Ø350 mm` bore, `220 mm` height | Centered at `X = 680, Y = 0, Z = 1345–1565`; `6` blades |
| **Hot Water Tank & Heaters** | `400 × 400 × 320` at `X = 1050–1450` | `2 × 4.5 kW` (`9.0 kW`) immersion heaters, `240 mm` water fill (`~38 kg`) |
| **Piping** | `Ø27 mm` supply / `Ø34 mm` return | Includes `V1` flow-control valve, `V2` bypass valve, rotameter |
