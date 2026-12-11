# Design Methodology

## 1. Cooling Tower Configuration Rationale
The rig adopts a **cross-flow, induced-draft** architecture:
- **Cross-flow:** Water falls vertically (`-Z`) from an open-top perforated distribution basin while air enters horizontally (`+X`) across the fill face. This allows straightforward side access for sliding a **removable fill cassette** in and out, and keeps the water distribution basin accessible at the top for inspection and hole-pattern checks.
- **Induced draft:** Placing the `Ø350 mm` axial fan at the top exhaust stack pulls air uniformly through the inlet louvres and fill, reducing hot-air recirculation compared with forced-draft blowers at this lab scale.

![Cross-Sectional View and Cross-Flow Arrangement](../images/generated_diagrams/cooling_tower_cross_section_and_flows.png)

---

## 2. Mechanical Subsystems (CAD Model Walkthrough)
All coordinates and dimensions below are verified directly from [`design/CAD/cooling_tower_model.py`](../design/CAD/cooling_tower_model.py):

### 2.1 Structural Frame & Viewing Casing
- **Frame:** `900 × 500 × 1610 mm` welded/bolted `30 × 30 mm` mild-steel square sections (`Frame`), with vertical legs elevating the cold water basin floor to `Z = 420 mm`.
- **Casing Panels:** Transparent `5 mm` acrylic side and end panels (`Side_panel_front`, `Side_panel_rear`, `End_panel`) allow direct visual inspection of water distribution, dry spots, and droplet carryover during tests.

### 2.2 Removable Jute Stick Fill Cassette
- **Fill Envelope:** `300 mm` depth (`X = 100–400 mm`) × `400 mm` width (`Y = -200..+200 mm`) × `600 mm` height (`Z = 620–1220 mm`), volume `0.072 m³`.
- **Baseline Stick Lattice:** `20` alternating crossed layers spaced at `30 mm` vertically (`10` layers spanning width `Y`, `10` layers spanning depth `X`), using `Ø10 mm` cylindrical sticks at `30 mm` horizontal pitch (`230` sticks, `79.0 m` total length, `2.48 m²` nominal surface area, `34.5 m²/m³` specific surface area, **`91.4%` void fraction**).
- **Cassette Installation & Bypass Prevention:** `8 mm` corner rails rest on `20 × 20 mm` steel support bars. Three `4 mm` steel **air-bypass baffles** (`X = 88 mm` below inlet; `X = 412 mm` above and below the fill) plus edge gaskets seal gaps so air cannot skip the packing.

<p align="center">
  <img src="../images/CAD_visualizations/jute_stick_fill_geometry.png" width="49%" alt="Jute Stick Fill Geometry"/>
  <img src="../images/CAD_visualizations/fill_cassette_and_baffles_arrangement.png" width="49%" alt="Cassette and Baffles Arrangement"/>
</p>

### 2.3 Air Inlet Louvres, Drift Eliminator & Fan Stack
- **Inlet Louvres:** `9` horizontal blades (`90 × 400 × 4 mm`) spaced at `68 mm` pitch tilted `-35°` (outer edge low) at `X = 0–90 mm` to guide horizontal air intake and reduce water splash-out.
- **Drift Eliminator:** `14` vertical chevron blades (`3 mm` thick, `29 mm` pitch, `80 mm` depth) placed `20 mm` downstream of the fill (`X = 420–500 mm`) to capture entrained droplets before the plenum.
- **Outlet Plenum & Fan Stack:** `400 mm` long plenum turns air upward (`+X → +Z`) into a `Ø350 mm` bore, `220 mm` high stack (`Z = 1345–1565 mm`) housing a `6`-blade axial fan and variable-speed motor.

![Air Circulation and Fan Arrangement](../images/CAD_visualizations/air_circulation_and_fan_arrangement.png)

### 2.4 Water Distribution & Heating Loop
- **Hot Water Tank & Heaters:** `400 × 400 × 320 mm` insulated tank containing `2 × 4.5 kW` (`9.0 kW` total) electric immersion heaters (`Immersion_heaters_(2_x_4.5_kW)`) with thermostat control (`TC`).
- **Pump & Piping (`Ø27 mm` supply, `Ø34 mm` return):** Circulation pump draws from the tank through a delivery riser fitted with a **bypass valve (`V2`)**, **flow-control valve (`V1`)**, **rotameter (`FI`)**, and **spray header** feeding the perforated distribution basin (`48` holes, `Ø6 mm`, `6 × 8` grid).
- **Cold Water Basin:** `900 × 440 × 160 mm` galvanized basin at `Z = 420–580 mm` (`~30 kg` working water volume at `60 mm` depth), returning cooled water to the tank.

![Water Distribution System](../images/CAD_visualizations/water_distribution_system.png)

---

## 3. Identified Design Items Requiring Further Engineering
1. **Material Formulation:** Jute-stick surface treatment / moisture stabilization method is pending material R&D (no polymer binder assumed).
2. **Low Specific Surface Area:** Crossed `Ø10 mm` sticks at `30 mm` pitch yield `~34.5 m²/m³`, lower than commercial film fills. Tighter pitch or multi-geometry test cassettes may be evaluated experimentally.
3. **CAD Instrumentation Completion:** Differential pressure taps (`PDI`), anemometer (`AI`), and fan power meter (`JI`) need to be added to the CAD model before fabrication drawings are finalized.
4. **Cassette Sealing & Basin Leveling:** Perimeter gaskets and distribution-basin leveling screws must be detailed to prevent air bypass and dry zones.
