# Problem Statement & Engineering Objectives

## 1. Engineering Problem Statement
Conventional cooling towers rely heavily on moulded PVC fills whose replacement can be expensive and import-dependent. While jute sticks represent an abundant, low-cost lignocellulosic agricultural residue in Bangladesh, raw organic media face serious engineering unknowns in a warm, continuously wet environment:
- **Thermal Transfer:** Can a jute stick-based fill achieve an acceptable **Merkel number ($KaV/L$)** and cooling effectiveness compared with conventional PVC fill?
- **Aerodynamic Penalty:** What air-side pressure drop ($\Delta P$) does it create across typical face velocities (`1.0–2.5 m/s`), and how does that affect induced-draft fan power?
- **Wet Durability & Swelling:** Lignocellulosic sticks absorb water and can swell, warp, shed particles, or support biological growth, potentially narrowing air channels and degrading performance over repeated wetting cycles.
- **Bypass & Distribution Sensitivity:** In a small laboratory rig, air bypassing around the fill cassette or uneven dripping from the distribution basin can skew measured thermal performance.

To answer these questions rigorously, an instrumented, repeatable **cross-flow induced-draft test rig** with an interchangeable fill cassette is required.

---

## 2. Primary Engineering Objectives
1. **Design a modular cross-flow induced-draft test rig** (`900 × 500 × 1610 mm` frame) with a removable `300 × 400 × 600 mm` fill cassette, transparent acrylic inspection panels, and air-bypass baffles.
2. **Screen and characterize jute stick-based fill media** for surface wetting, water absorption, dimensional stability, and safe moisture-resistant treatment without assuming unconfirmed polymer binders.
3. **Perform baseline air-side CFD modeling** in SolidWorks Flow Simulation (and prepared Ansys Fluent geometry) to examine airflow uniformity, plenum recirculation, and porous pressure drop before fabrication.
4. **Integrate controlled heat load and instrumentation** (`9 kW` electric tank heating, `10–30 L/min` water circulation, dry/wet-bulb sensors, differential pressure gauge, anemometer, and fan power meter).
5. **Quantify thermal and hydraulic performance** via cooling range, approach, effectiveness, Merkel number ($KaV/L$), evaporation rate, and $\Delta P$ across multiple $L/G$ ratios, benchmarked against a conventional PVC reference fill.

---

## 3. Documented Inconsistencies Across Early Project Files
During repository consolidation, several parameter differences were identified between early conceptual notes and the current parametric CAD model. Rather than guessing, all discrepancies are preserved transparently below:

| Parameter | Early Concept Notes (`Cooling_Tower_Project.md`) | Current CAD & Simulation Baseline (`cooling_tower_model.py` / `Project_Explanation...md`) | Resolution Status |
|---|---|---|---|
| **Fill cartridge geometry** | Cylindrical cage (`Ø350 × 600 mm`) holding `34` vertical parallel plates (`200 × 220 × 2 mm`, `15 mm` pitch) | Rectangular removable cassette (`300 × 400 × 600 mm`) with `20` crossed layers of `Ø10 mm` cylindrical jute sticks (`30 mm` pitch, `230` sticks) | **Current CAD uses rectangular crossed-stick cassette**; removable cassette design can also hold alternative sample geometries later. |
| **Air face area** | `~0.10 m²` | `0.24 m²` (`400 × 600 mm`) | Current CAD & CFD use `0.24 m²`. |
| **Distribution basin holes** | `102` holes (`Ø4 mm`) on `510 × 220 mm` floor | `48` holes (`6 × 8` grid, `Ø6 mm`, `50 × 48.5 mm` pitch) on `300 × 400 mm` envelope | Current CAD uses `48 × Ø6 mm`; hole sizing to be verified against `10–30 L/min` head-loss during fabrication. |
| **Operating flow ranges** | Water `10–20 L/min`; Air `1.0–1.5 m/s` | Water `10–30 L/min` (`40–50 °C`); Air `1.0–2.5 m/s` | Expanded matrix in current CAD documentation; `9 kW` heater limits range at `30 L/min` to `4.3 K`. |
| **Fill material & treatment** | Early notes state no unconfirmed polymer resin; one internal note mentioned a polymer binder | Strict constraint: **jute stick-based fill only**; no unconfirmed polymer binder or treatment is assumed | Confirmed: binder/treatment pending material R&D. |
