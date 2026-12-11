# Fabrication Plan (Proposed)

> **Status:** Proposed fabrication plan. Physical manufacturing has not started. Before fabrication, finalize CAD tolerances, add `PDI`/`AI`/`JI` ports, and run a structural FEA check on the steel frame.

---

## 1. Jute Stick Fill Preparation & Coupon Evaluation
1. **Raw Material Sourcing & Sizing:** Select uniform, dry jute sticks (baseline CAD assumes `Ø10 mm` cylindrical sticks cut to `300 mm` and `400 mm` lengths; `230` sticks / `~79 m` per `300 × 400 × 600 mm` cassette).
2. **Treatment & Joining R&D:** Evaluate safe moisture-resistant treatments/preservatives and mechanical joining (e.g., notched cross-bars or stainless tie rods/spacers) without introducing unconfirmed polymer composite binders.
3. **Pre-Assembly Screening:** Perform 24-hour and 7-day soak tests to measure water absorption, swelling (% diameter increase), leaching, and biological growth before assembling full cassettes.
4. **Reference Fill Cassette:** Fabricate an identical `300 × 400 × 600 mm` cassette holding conventional PVC fill (splash bars or commercial PVC packing) for controlled side-by-side comparison.

---

## 2. Structural Rig & Casing Fabrication
| Subsystem | Materials & Dimensions (from CAD) | Fabrication Notes |
|---|---|---|
| **Support Frame** | `30 × 30 mm` mild-steel square tubing (`900 × 500 × 1610 mm`) | Weld/bolt square, check level; verify Factor of Safety `> 3` for ~`30 kg` basin + ~`38 kg` tank + fan/motor loads |
| **Cold Water Basin & Hot Water Tank** | Galvanized steel sheet (`900 × 440 × 160 mm` basin; `400 × 400 × 320 mm` tank) | Watertight seams, leak test 24 h; insulate hot water tank externally to cut heat loss |
| **Viewing Casing Panels** | `5 mm` clear acrylic sheet (`Side_panel_front`, `Side_panel_rear`, `End_panel`) | Removable front panel with silicone gaskets for quick cassette swap and visual wetting checks |
| **Cassette Rails & Air-Bypass Baffles** | `8 mm` cassette rails, `20 × 20 mm` steel supports, `4 mm` steel baffles (`X=88, 412 mm`) | Install EPDM/neoprene edge seals around cassette perimeter to eliminate bypass airflow |
| **Inlet Louvres & Drift Eliminator** | `9` tilted louvre blades (`-35°`); `14` chevron drift blades (`80 mm` depth) | Ensure rigid blade spacing and drainage back into cold water basin |

---

## 3. Mechanical & Electrical Subsystems
- **Water Distribution Basin (`320 × 420 × 90 mm`):** Drill `48 × Ø6 mm` holes (`6 × 8` grid, `50 × 48.5 mm` pitch), deburr cleanly, and add leveling screws so flow splits evenly across all holes.
- **Water Circuit:** Circulation pump, `Ø27 mm` supply riser / `Ø34 mm` cold return, `V1` flow-control valve, `V2` bypass valve, rotameter (`FI`), and spray header.
- **Heating & Safety:** `2 × 4.5 kW` (`9.0 kW`) immersion heaters (`TC` thermostat + over-temperature cut-off), residual-current device (RCD), earthing, and guarded hot surfaces.
- **Air System:** `Ø350 mm` cylindrical stack (`220 mm` height) with `6`-blade axial fan and variable-speed motor controller (`VFD` or speed regulator).
