# Simulation Methodology

## 1. Role of CFD in This Project
Computational Fluid Dynamics (CFD) serves as a **dry-air aerodynamic design aid**—not a substitute for wet cooling tower testing. Specifically, CFD is used to:
- Check airflow uniformity across the fill inlet face (`400 × 600 mm`).
- Detect dead zones or recirculation vortices in the outlet plenum and fan stack.
- Estimate dry-air pressure drop ($\Delta P$) across inlet louvres, fill, and drift eliminator once porous resistance parameters are calibrated against micromanometer measurements.

**Physical Limitation:** Standard steady-state single-phase CFD does not capture falling water films over individual jute sticks, droplet splashing, or coupled evaporative cooling. Thermal performance ($KaV/L$) will be determined experimentally.

---

## 2. Prepared Simulation Environments

| Software | Geometry File | Status | Purpose |
|---|---|---|---|
| **SolidWorks Flow Simulation 2025 SP1.2** | `SolidWorks_FlowSim_Simplified.SLDASM` (two versions: porosity-only & upgraded internal w/ louvres, drift blades, fan) | **Executed (Runs 1 & 2 at `1.5 m/s`)** | Baseline dry-air internal flow, pressure drop, and flow trajectories |
| **Ansys Fluent** | `Fluent_Air_Domain.step` (`6` named fluid zones: `inlet`, `fill`, `gap`, `drift`, `plenum`, `stack`) | **Prepared (Unrun)** | Planned Stage A dry-air cross-check & Stage B indicative DPM droplet trajectory study |

![CFD Simulation Domains and Boundary Conditions](../images/simulation_visualizations/simulation_domain_and_boundary_conditions.png)

---

## 3. Existing SolidWorks Flow Simulation Models (Runs 1 & 2)

Both executed runs used **SolidWorks Flow Simulation 2025 x64 (SP1.2, build 6588)** solving steady-state Reynolds-Averaged Navier–Stokes (RANS) equations with gravity (`-9.81 m/s²` in `Z`), adiabatic no-slip walls, and air as the working fluid (`HeatTransfer = Off`, `Humidity = Off`, `Transient = Off`).

| Parameter | Run 1 (`Dry_air`) | Run 2 (`Dry_air_simulation_1`) |
|---|---|---|
| **Analysis Type** | `External` (`ProblemType = 0`) — *misconfigured* | `Internal` (`ProblemType = 1`) — *corrected* |
| **Geometry** | Shell + porous fill block + porous drift block | Shell + **explicit 9 inlet louvres** + porous fill block + **explicit 14-blade drift eliminator** + **stationary axial fan** |
| **Inlet BC** | Inlet Velocity `1.5 m/s`, `303.2 K` (`30.05 °C`), `5%` TI | Inlet Velocity `1.5 m/s`, `298.15 K` (`25.0 °C`), `5%` TI |
| **Outlet BC** | Environment Pressure `101,325 Pa` | Environment Pressure `101,325 Pa` |
| **Porous Material** | Pre-Defined `Unidirectional` (`ε = 0.5`, uncalibrated `20 Pa @ 0.01 kg/s` on `0.01 m² × 0.1 m`) on both fill & drift blocks | Same Pre-Defined `Unidirectional` (`ε = 0.5`) on fill block only |
| **Mesh** | `87,048` fluid cells (`Nx=10, Ny=6, Nz=12` + Local Mesh level 3) | `2,120,046` fluid cells (`Nx=38, Ny=18, Nz=44` + Local Mesh level 3) |
| **Solver Time / Iters** | `76 s`, `151` iterations (`1.70` travels) | `4,189.9 s` (`~70 min`), `257` iterations (`1.00` travel) |

---

## 4. Required Next Improvements Before Final Reporting
1. **Replace the Pre-Defined `Unidirectional` (`ε = 0.5`) placeholder** with a User-Defined `Jute_Stick_Fill` (`Porosity = 0.914`, `Dependency on velocity` with $A_X = 4.6\;\text{kg/m}^4$), and calibrate $A_X$ to experimental manometer data once built.
2. **Execute a 3-level Mesh-Independence Study** (e.g., coarse/medium/fine keeping $\Delta P_{\text{fill}}$ variation `< 3%`).
3. **Resolve the outlet vortex backflow warning (`2.19%`) in Run 2** by either replacing the stationary fan geometry with a Moving Reference Frame (rotating region) / Fan Curve BC or extending the stack outlet.
4. **Run the full `1.0, 1.5, 2.0, 2.5 m/s` velocity sweep** and compare simulated vs. measured velocity traverses (`AI`).

Detailed solver telemetry and plots are in [`simulation/simulation_notes.md`](../simulation/simulation_notes.md) and [`simulation/results/results_summary.md`](../simulation/results/results_summary.md).
