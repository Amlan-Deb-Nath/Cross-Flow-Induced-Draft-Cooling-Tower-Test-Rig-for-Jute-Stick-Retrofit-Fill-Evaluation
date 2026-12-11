# Jute-Stick Cross-Flow Induced-Draft Cooling Tower Test Rig

**A project proposal for the ASHRAE BUET Chapters** — *Design and Development of a Cross-Flow Induced Draft Cooling Tower Test Rig for Performance Evaluation of Jute Stick Fill as a Retrofit Material.*

> **Project Status:** **Concept Design & Preliminary CFD Stage (Proposal Under Development).**  
> The CAD assembly, P&ID instrumentation layout, analytical heat-and-mass transfer framework, and two baseline dry-air SolidWorks Flow Simulation runs have been completed. Material screening of jute-stick fill, physical rig fabrication, experimental testing, and CFD porous-resistance calibration remain **proposed future work**.

---

## 1. Overview & Motivation

Industrial HVAC systems, textile mills, and power plants in Bangladesh rely heavily on wet cooling towers whose thermal performance and fan energy consumption depend strongly on the internal **fill packing**. Conventional towers use imported moulded PVC fills, which raise replacement costs and contribute to plastic waste when fouled or damaged.

**Jute sticks**—the abundant woody agricultural residue left after jute fibre extraction in Bangladesh—are inexpensive, renewable, and locally available. This project proposes a **laboratory-scale cross-flow induced-draft cooling tower test rig** built around a **removable fill cassette** (`300 × 400 × 600 mm`), enabling direct, repeatable comparison of **jute stick-based fill** against a conventional reference fill under controlled air and water flow conditions.

---

## 2. Problem Statement

Existing commercial towers often suffer performance degradation due to fouled or aged PVC fill, while small- and medium-scale local industries face high import costs for replacement media. However, replacing conventional fill with a natural lignocellulosic material such as jute sticks cannot be assumed viable without experimental evidence. A controlled test platform is needed to answer:

1. What cooling range, approach, effectiveness, and **Merkel number ($KaV/L$)** can a jute stick-based fill achieve relative to conventional PVC fill under matched liquid-to-gas ($L/G$) ratios?
2. What is its air-side pressure drop ($\Delta P$) and specific fan power penalty?
3. How do water absorption, swelling, biological growth, and repeated wetting cycles affect its dimensional stability and durability?

---

## 3. Project Objectives

1. **Test Rig Design:** Develop a modular laboratory-scale cross-flow induced-draft cooling tower (`900 × 500 × 1610 mm` steel frame) with an interchangeable fill cassette and transparent acrylic viewing panels.
2. **Jute-Stick Fill Screening:** Prepare and evaluate jute stick-based fill configurations (crossed-stick lattice in the baseline CAD; removable cassette supports alternative geometries), assessing wettability, water absorption, swelling, and safe preservation/treatment without assuming unconfirmed binders.
3. **Preliminary CFD Analysis:** Model dry-air flow distribution, plenum behavior, and pressure drop using SolidWorks Flow Simulation (and a prepared Ansys Fluent domain) to identify air-bypass or recirculation risks prior to fabrication.
4. **Experimental Benchmarking:** Measure water and air dry/wet-bulb temperatures, water flow rate, air face velocity, fill pressure drop, fan power, and make-up water across planned operating sweeps, then compute $KaV/L$ and compare against a PVC reference fill.
5. **Retrofit Feasibility:** Assess pressure drop, thermal effectiveness, durability, and local fabrication economics for industrial retrofit suitability.

---

## 4. Working Principle

In a **cross-flow induced-draft** configuration:

- **Water path (`-Z` downward):** Water heated in an insulated tank (`2 × 4.5 kW` electric immersion heaters) is pumped through a flow-control valve (`V1`) and rotameter (`FI`) to a perforated **hot water distribution basin** (`48` holes, `Ø6 mm`), dripping downward over the fill into the cold water basin before recirculating. A bypass valve (`V2`) trims pump flow.
- **Air path (`+X` horizontal → `+Z` exhaust):** A top-mounted `Ø350 mm` variable-speed axial fan pulls ambient air sideways through **9 inlet louvres**, horizontally across the falling water inside the fill, through a **14-blade chevron drift eliminator**, into the outlet plenum, and vertically out the fan stack.
- **Cooling mechanism:** Simultaneous sensible heat transfer and evaporation of roughly `~1%` of the circulating water removes latent heat, driving the cold water temperature toward the **ambient air wet-bulb temperature ($T_{wb,in}$)**.

![Cross-Sectional View and Cross-Flow Arrangement](images/generated_diagrams/cooling_tower_cross_section_and_flows.png)

---

## 5. Design Overview & Key Specifications

The current CAD assembly ([`Cooling_Tower_Test_Rig (1).SLDASM`](design/CAD/full_rig/Cooling_Tower_Test_Rig%20(1).SLDASM), generated parametrically via [`cooling_tower_model.py`](design/CAD/cooling_tower_model.py)) contains 36 sub-components.

| Parameter | Baseline CAD Value | Notes / Verification Status |
|---|---|---|
| Overall rig frame (`L × W × H`) | `900 × 500 × 1610 mm` | `30 × 30 mm` mild-steel frame; CAD dimension |
| Fill cassette envelope (`D × W × H`) | `300 × 400 × 600 mm` (`0.072 m³`) | Removable cassette with `8 mm` rails |
| Jute stick lattice (baseline CAD) | `230` sticks (`Ø10 mm`), `30 mm` pitch, `20` crossed layers | `79.0 m` total stick length; `91.4%` void fraction; `34.5 m²/m³` |
| Air inlet face area | `0.24 m²` (`400 × 600 mm`) | `9` inlet louvres (`-35°` tilt) |
| Drift eliminator | `14` chevron blades (`80 mm` depth) | Positioned `20 mm` downstream of fill (`X = 420–500 mm`) |
| Induced-draft fan stack | `Ø350 mm` bore, `220 mm` height | `6`-blade axial fan, variable-speed motor |
| Heating capacity | `2 × 4.5 kW = 9.0 kW` | Caps steady-state cooling range (`12.9 K` at `10 L/min`, `4.3 K` at `30 L/min`) |
| Proposed operating ranges | Water: `10–30 L/min` (`40–50 °C`); Air: `1.0–2.5 m/s` | Proposed test matrix; not yet tested |

<p align="center">
  <img src="images/project_images/Fig1_CAD_Model.png" width="48%" alt="3D CAD Model"/>
  <img src="images/project_images/Fig2_PID_Schematic.png" width="48%" alt="P&ID Schematic"/>
</p>
<p align="center">
  <em>Left: Labelled 3D CAD assembly (<a href="images/project_images/Fig1_CAD_Model.png">Fig1_CAD_Model.png</a>). Right: Process & Instrumentation Schematic (<a href="images/project_images/Fig2_PID_Schematic.png">Fig2_PID_Schematic.png</a>).</em>
</p>

See [`design/drawings/cad_specifications.md`](design/drawings/cad_specifications.md) and [`docs/design_methodology.md`](docs/design_methodology.md) for dimensioned drawings, sub-assembly breakdowns, and documented parameter differences between early concept notes and the current CAD.

---

## 6. Simulation Overview (Actual Status)

Two steady-state, isothermal dry-air CFD runs have been executed in **SolidWorks Flow Simulation 2025 SP1.2** at an inlet face velocity of `1.5 m/s`. Neither thermal/evaporative CFD nor Ansys Fluent runs have been executed yet.

| Run | Folder / Config | Mesh Cells | Key Findings & Diagnostics |
|---|---|---|---|
| **Run 1 (`Dry_air`)** | [`run1_simplified_external`](simulation/source_files/run1_simplified_external/) | `87,048` fluid | **Misconfigured as `External` flow**, causing streamlines to leak outside the casing (`0.00791 kg/s` / `1.85%` mass imbalance). Used uncalibrated Pre-Defined `Unidirectional` porous medium (`ε = 0.5`), giving `152.32 Pa` total ΔP. |
| **Run 2 (`Dry_air_simulation_1`)** | [`run2_detailed_internal`](simulation/source_files/run2_detailed_internal/) | `2,120,046` fluid | **Corrected to `Internal` flow** with explicit inlet louvres, chevron drift blades, and stationary fan geometry. Mass conservation improved to `1.99 × 10⁻⁸ kg/s`. Fill ΔP = `98.67 Pa` (still using uncalibrated `ε = 0.5` placeholder instead of `ε = 0.914`); `2.19%` outlet vortex backflow warning at stationary fan exit. |

<p align="center">
  <img src="images/simulation_visualizations/flowsim_run2_internal_trajectories_midplane.png" width="48%" alt="Run 2 Flow Trajectories"/>
  <img src="simulation/plots/sim_run1_vs_run2_and_analytical_baseline.png" width="48%" alt="Simulation Comparison vs Analytical Baseline"/>
</p>

Full solver telemetry, goal convergence plots, mesh diagnostics, and the calibration roadmap are documented in [`simulation/simulation_notes.md`](simulation/simulation_notes.md) and [`simulation/results/results_summary.md`](simulation/results/results_summary.md).

---

## 7. Current Project Status & Future Plan

| Phase | Status | Key Deliverables |
|---|---|---|
| **1. Concept & Mechanical CAD** | **Completed** | Parametric CAD ([`cooling_tower_model.py`](design/CAD/cooling_tower_model.py)), SolidWorks assemblies, P&ID, dimensioned drawings, analytical Merkel & heater-limit calculations |
| **2. Dry-Air CFD Baseline** | **Ongoing** | Run 1 & Run 2 executed; **next:** replace `ε = 0.5` porous placeholder with `ε = 0.914` (`A_x = 4.6 kg/m⁴`), run 3-level mesh independence, sweep `1.0–2.5 m/s`, add fan curve |
| **3. Jute Fill Material R&D** | **Proposed** | Jute-stick sizing, safe preservative/surface treatment screening, wet swelling & water absorption coupon tests |
| **4. Rig Fabrication & Instrumentation** | **Proposed** | Steel frame, acrylic casing, basins, tank, `9 kW` heaters, pump, `TI-1/2`, `DBT/WBT`, `FI`, `PDI`, `AI`, `JI`, cassette edge sealing |
| **5. Commissioning & Lab Testing** | **Proposed** | Empty-cassette baseline, dry/wet ΔP vs face velocity, steady-state jute vs PVC comparative runs (`≥ 3` repeats) |
| **6. Validation & Retrofit Study** | **Proposed** | Fit CFD porous resistance to measured ΔP, correlate $KaV/L = c(L/G)^{-n}$, evaluate industrial retrofit feasibility |

See [`implementation/implementation_roadmap.md`](implementation/implementation_roadmap.md) and [`images/generated_diagrams/project_workflow_and_roadmap.png`](images/generated_diagrams/project_workflow_and_roadmap.png).

---

## 8. Repository Navigation

- [`docs/`](docs/) — Engineering background, problem statement, design methodology, Merkel & psychrometric theory, CFD methodology, experimental plan, and performance evaluation.
- [`design/`](design/) — SolidWorks assemblies/parts, STEP geometry, CadQuery generator, dimensioned drawings, and P&ID documentation.
- [`simulation/`](simulation/) — SolidWorks Flow Simulation XML configs, goal convergence logs, extracted CSV summaries, mesh notes, convergence plots, and setup guides.
- [`images/`](images/) — Project CAD renders, SolidWorks section/flow-trajectory captures, and generated technical diagrams.
- [`analysis/`](analysis/) — Reproducible Python performance model, analytical heater-limit envelope, and experimental data logging template.
- [`implementation/`](implementation/) — Fabrication plan, experimental setup, testing procedure, and phased roadmap.
- [`team/team_contributions.md`](team/team_contributions.md) — Team roster and documented responsibilities.
- [`references/references.md`](references/references.md) — Standards, handbooks, and CAD/CFD references to consult.

---

## 9. Team Contributions

| Team Member | Department & Batch | Documented Role | Summary |
|---|---|---|---|
| **Shreyasee Kundu** | ME '22, BUET | **Team Leader** | Overall project coordination and proposal leadership |
| **Aujeya Medha** | ME '22, BUET | **R&D** | Jute-stick fill material research and development scope |
| **Amlan Deb Nath** | ME '22, BUET | **Simulation and Design** | CAD preparation and SolidWorks Flow Simulation runs (`Dry_air`, `Dry_air_simulation_1`) |
| **Ucchash Hore** | ME '22, BUET | **Financial and feasibility study** | Equipment budgeting and feasibility planning |

See [`team/team_contributions.md`](team/team_contributions.md) for evidence-based contribution details and items pending team confirmation.
