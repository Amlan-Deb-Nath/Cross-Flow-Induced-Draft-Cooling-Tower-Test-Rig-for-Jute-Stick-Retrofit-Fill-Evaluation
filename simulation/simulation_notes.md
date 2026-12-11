# Simulation Notes & Diagnostic Audit

This document records the exact configuration, solver behavior, verified diagnostics, and required improvements for the existing CFD simulations in `simulation/source_files/`.

---

## 1. Software & Environment
- **Solver Executed:** Dassault Systèmes **SOLIDWORKS Flow Simulation 2025 x64 (SP1.2, build 6588)** (`efdsolver.exe`)
- **Prepared / Unrun:** Ansys Fluent domain ([`fluent_setup/Fluent_Setup_Guide.md`](source_files/fluent_setup/Fluent_Setup_Guide.md) and [`Fluent_Air_Domain.step`](../design/CAD/fluent_air_domain/Fluent_Air_Domain.step)), SolidWorks Droplet Particle Study, and Frame Static Structural FEA.

---

## 2. Detailed Comparison of Executed Runs

| Setting / Metric | Run 1 (`Dry_air`) | Run 2 (`Dry_air_simulation_1`) |
|---|---|---|
| **Source Folder** | [`source_files/run1_simplified_external`](source_files/run1_simplified_external/) | [`source_files/run2_detailed_internal`](source_files/run2_detailed_internal/) |
| **Problem Type** | `External` (`ProblemType = 0`) — **error** | `Internal` (`ProblemType = 1`) — **fixed** |
| **Geometry** | Shell + porous fill + porous drift block | Shell + explicit `9` inlet louvres + porous fill + explicit `14`-blade drift eliminator + stationary `6`-blade axial fan |
| **Porous Volume** | `0.0912 m³` (fill `0.072` + drift `0.0192 m³`) | `0.0720 m³` (fill block only) |
| **Porous Material Assigned** | Pre-Defined `Unidirectional` (`Porosity = 0.5`, `Pressure1Table = 0/0/0.01/20` on `0.01 m² × 0.10 m`) | Pre-Defined `Unidirectional` (`Porosity = 0.5`, `Pressure1Table = 0/0/0.01/20`) |
| **Inlet BC** | Inlet Velocity `1.5 m/s`, `303.2 K` (`30.05 °C`), `5%` TI, `Area = 0.24453 m²` | Inlet Velocity `1.5 m/s`, `298.15 K` (`25.0 °C`), `5%` TI, `Area = 0.22198 m²` (reduced by louvres) |
| **Outlet BC** | Environment Pressure `101,325 Pa`, `Area = 0.09621 m²` | Environment Pressure `101,325 Pa`, `Area = 0.08490 m²` (reduced by fan hub/blades) |
| **Heat Transfer / Humidity** | `Off` / `Off` (isothermal dry air) | `Off` / `Off` (isothermal dry air) |
| **Mesh Fluid Cells** | `87,048` (`8,860` solid; `13,204` partial) | `2,120,046` (`174,578` solid; `85,174` partial) |
| **Iterations / CPU Time** | `151` iterations (`1.70` travels) / `76.3 s` | `257` iterations (`1.00` travel) / `4,189.9 s` (`69.8 min`) |
| **Solver Warnings** | None logged, but streamlines leak externally | `A vortex crosses the pressure opening : Environment Pressure 2 ; Inlet flow/outlet flow = 0.0219376` (`~2.19%` outlet recirculation) |

---

## 3. Critical Issues Identified in Current Simulations

1. **Run 1 External Flow Leakage:** Because `ProblemType = 0` (`External`), air enters and circulates outside the casing walls (visible in [`flowsim_run1_external_trajectories_iso.png`](../images/simulation_visualizations/flowsim_run1_external_trajectories_iso.png)), causing a `0.00791 kg/s` (`1.85%`) inlet-to-outlet mass imbalance (`0.4275` vs `-0.4196 kg/s`). **Resolved in Run 2** (`Internal` mode reduced imbalance to `1.99 × 10⁻⁸ kg/s`).
2. **Uncalibrated Pre-Defined Porous Medium (`ε = 0.5`):** Both Run 1 and Run 2 used SolidWorks' built-in Pre-Defined `Unidirectional` template (`Porosity = 0.5`, `20 Pa` at `0.01 kg/s` across `0.01 m² × 0.10 m`), instead of the rig's actual `91.4%` voidage (`0.914`) and estimated resistance ($A_X = 4.6\;\text{kg/m}^4$). Consequently, simulated fill $\Delta P$ is **`98.7–102.8 Pa`** rather than the **`~3.1 Pa`** hand-calculation target at `1.5 m/s`.
3. **Outlet Vortex Warning in Run 2 (`2.19%`):** Modeling the `6`-blade axial fan as a **stationary solid** creates wake swirl right beneath the `Environment Pressure 2` exit lid. Future runs should either use a **Fan Curve boundary condition** / **Rotating Region** or extend the exhaust duct above the blades.
4. **Incomplete Parametric & Mesh Studies:** Cloned project folders `2/`, `3/`, and `New/2/` contain only geometry/BC setup files (`*.fbd`, `*.gdb`) and were not solved. No mesh-independence check or `1.0–2.5 m/s` velocity sweep has been completed yet.

---

## 4. Excluded Large Binary Files (`.gitignore`)
SolidWorks Flow Simulation generates large binary field and temporary solver files (`e:\Study\ASHRAE\2\1` = `42.21 MB`; `e:\Study\ASHRAE\2\New\1` = `819.08 MB`, including a `305.71 MB` `1.fld` file and `~300 MB` in `$results_tmp/`). Per GitHub size limits and clean version-control practice, `*.fld`, `*.cpt`, `*.fbd`, `*.gdb`, `*.geom`, `*.ps_data`, `*.stdout`, `$results_tmp/`, and `$rpr_data/` are excluded via [`.gitignore`](../.gitignore), while all XML configs, solver logs, and full `Goals.DAT` iteration histories are preserved in [`source_files/`](source_files/).
