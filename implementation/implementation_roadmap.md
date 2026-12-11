# Implementation Roadmap

This roadmap clearly separates **Completed**, **Ongoing**, and **Proposed Future** activities, including required resources, dependencies, and deliverables.

![Project Workflow and Implementation Status](../images/generated_diagrams/project_workflow_and_roadmap.png)

---

## 1. Completed Activities
- **Concept Architecture & Parametric CAD:** Completed `cooling_tower_model.py`, 36-part SolidWorks assembly (`Cooling_Tower_Test_Rig (1).SLDASM`), P&ID (`Fig2_PID_Schematic.png`), and dimensioned orthographic drawing (`Fig3_Dimensioned_Drawing.png`).
- **Analytical Design Framework:** Derived psychrometric, 4-point Chebyshev Merkel ($KaV/L$), heater-limit (`9.0 kW`), and porous pressure-drop baseline calculations (`cooling_tower_performance.py`).
- **Initial CFD Setup & Baseline Runs:** Prepared simplified CFD assemblies (`SolidWorks_FlowSim_Simplified.SLDASM`, `Fluent_Air_Domain.step`) and executed two SolidWorks Flow Simulation dry-air runs (`Dry_air`, `Dry_air_simulation_1`).

---

## 2. Ongoing Activities (Immediate Next Steps)

| Task | Dependencies | Expected Deliverable |
|---|---|---|
| **Fix Porous Media & Fan BCs in SolidWorks CFD** | Existing `New/SolidWorks_FlowSim_Simplified.SLDASM` | Replace `ε = 0.5` placeholder with `Porosity = 0.914`, $A_X = 4.6\;\text{kg/m}^4$; resolve `2.19%` outlet vortex warning |
| **Mesh-Independence & Velocity Sweep** | Updated SolidWorks Flow Simulation project | 3-level mesh check (`< 3%` ΔP change) + `1.0, 1.5, 2.0, 2.5 m/s` air curves |
| **Complete CAD Instrumentation & Frame FEA** | `Cooling_Tower_Test_Rig (1).SLDASM` | Add `PDI`, `AI`, `JI` models; static FEA verifying frame FOS `> 3` |

---

## 3. Proposed Future Phases

| Stage | Activities & Measurements | Equipment / Materials | Deliverables |
|---|---|---|---|
| **Phase 3: Material Preparation & Characterization** | Source jute sticks; test safe preservation/treatments; measure 24 h / 7 d water absorption, swelling, wettability, and wet strength | Jute sticks, mechanical fasteners/spacers, treatment options, precision scale, caliper | Screened jute-stick fill cassette (`300 × 400 × 600 mm`) + durability baseline |
| **Phase 4: Rig Fabrication & Systems Integration** | Weld steel frame; assemble acrylic panels, basins, `400×400×320 mm` tank, `2×4.5 kW` heaters, pump, `V1/V2`, rotameter, `Ø350 mm` fan & controller, sensors & DAQ | Mild steel, acrylic, GI sheet, pump, `9 kW` heaters, RCD, RTDs, RH/WB probes, micromanometer, anemometer | Commissioned, leak-tested, calibrated test rig |
| **Phase 5: Experimental Testing** | Empty-cassette check; dry/wet ΔP (`1.0–2.5 m/s`); comparative thermal tests (`10–30 L/min`, `40–50 °C`, `≥ 3` repeats) for jute vs. PVC fill | Calibrated rig + reference PVC cassette + data logger | Clean experimental dataset (`experimental_log_template.csv`) |
| **Phase 6: Calibration, Optimization & Retrofit Assessment** | Fit CFD $A_X$ to manometer ΔP; compute $KaV/L = c(L/G)^{-n}$; evaluate tighter stick pitch/cassette designs; assess industrial retrofit economics | Python analysis scripts + SolidWorks / Ansys Fluent | Validated CFD model, $KaV/L$ comparison curves, retrofit feasibility report |
