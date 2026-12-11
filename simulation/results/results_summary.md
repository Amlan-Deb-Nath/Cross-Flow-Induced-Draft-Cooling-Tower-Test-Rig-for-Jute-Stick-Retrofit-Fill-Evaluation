# Simulation Results Summary

All values below are extracted directly from `1.info.json`, `project_results.xml`, and `Goals.DAT/*.txt` in [`../source_files/`](../source_files/). No values have been extrapolated or fabricated.

---

## 1. Extracted Numerical Results (`v_inlet = 1.5 m/s`, Dry Isothermal Air)

| Metric | Run 1 (`Dry_air`, External) | Run 2 (`Dry_air_simulation_1`, Internal + Louvres/Fan) | Interpretation |
|---|---|---|---|
| **Inlet Mass Flow (`SG 2`)** | `+0.427518 kg/s` | `+0.394675 kg/s` | Run 2 area (`0.2220 m²`) reduced by louver blade thickness |
| **Outlet Mass Flow (`SG 5`)** | `-0.419609 kg/s` | `-0.394675 kg/s` | Run 1 leaks `1.85%`; Run 2 conserves mass to `1.99e-8 kg/s` |
| **Inlet Velocity (`SG 3`)** | `1.500 m/s` | `1.500 m/s` | Prescribed normal inlet velocity |
| **Outlet Stack Velocity (`SG 6`)** | `3.791 m/s` | *(not monitored as SG6; SG6 is pre-fill P)* | Matches `~3.74 m/s` analytical stack velocity |
| **Inlet Static Pressure (`SG 1`)** | `101,459.53 Pa` | `101,459.64 Pa` | Driven upward by uncalibrated porous resistance |
| **Pre-Fill Static Pressure (`SG 6`)** | *(not defined)* | `101,459.28 Pa` | Negligible `0.36 Pa` drop across inlet louvres alone |
| **Post-Fill Static Pressure (`SG 7`)** | `101,356.76 Pa` | `101,360.61 Pa` | Static pressure downstream of fill |
| **Outlet Static Pressure (`SG 4`)** | `101,307.21 Pa` | `101,306.80 Pa` | Near `101,325 Pa` environment pressure BC |
| **Fill Pressure Drop ($\Delta P_{\text{fill}}$)** | `102.77 Pa` (`SG1 - SG7`) | **`98.67 Pa`** (`Equation Goal 1 = SG6 - SG7`) | **Reflects Pre-Defined `Unidirectional` (`ε = 0.5`) placeholder**, not jute-stick target (`~3.1 Pa`) |
| **Total Rig Pressure Drop** | **`152.32 Pa`** (`Equation Goal 1`) | `152.85 Pa` (`SG1 - SG4`) | Downstream drift + plenum + stationary fan adds `~50–54 Pa` |

Full goal tables are saved in [`run1_goals_summary.csv`](run1_goals_summary.csv), [`run2_goals_summary.csv`](run2_goals_summary.csv), [`run1_vs_run2_comparison.csv`](run1_vs_run2_comparison.csv), and [`analytical_baseline_hand_calc.csv`](analytical_baseline_hand_calc.csv).

---

## 2. Convergence & Comparison Plots

### 2.1 Solver Goal Convergence (`Goals.DAT`)
![Goal Convergence Curves](../plots/sim_goal_convergence_curves.png)
- **What is shown:** Iteration-by-iteration convergence of gauge static pressures, $\Delta P$ equation goals, and inlet/outlet mass flow rates over 151 iterations (Run 1) and 257 iterations (Run 2).
- **Interpretation:** Both runs reach steady plateaus (`delta < 0.08 Pa` on pressures). Bottom panels clearly prove why switching from `External` (Run 1, `0.00791 kg/s` gap) to `Internal` (Run 2, `1.99e-8 kg/s` gap) was essential for mass conservation.

### 2.2 Simulation vs. Analytical Baseline Comparison
![Run 1 vs Run 2 and Analytical Baseline](../plots/sim_run1_vs_run2_and_analytical_baseline.png)
- **What is shown:** Comparison of Run 1 & Run 2 pressure-drop breakdowns (Panel A) and contrast against the analytical baseline curve for `C2 = 8 m⁻¹`, `Porosity = 0.914` (Panel B).
- **Interpretation:** The `~98.7–102.8 Pa` simulated fill pressure drop is ~32× higher than the `3.1 Pa` analytical estimate solely because both runs left the porous medium at SolidWorks' default Pre-Defined `Unidirectional` (`ε = 0.5`) setting. Updating this to User-Defined `Jute_Stick_Fill` (`ε = 0.914`, $A_X = 4.6\;\text{kg/m}^4$)—and subsequently fitting $A_X$ to experimental manometer data—is the immediate next CFD task.

---

## 3. Flow Trajectory Visualizations (SolidWorks 2025 Captures)

<p align="center">
  <img src="../../images/simulation_visualizations/flowsim_run1_external_trajectories_iso.png" width="48%" alt="Run 1 Isometric"/>
  <img src="../../images/simulation_visualizations/flowsim_run1_external_trajectories_midplane.png" width="48%" alt="Run 1 Midplane"/>
</p>
<p align="center">
  <em>Run 1 (<code>Dry_air</code>, External mode): Flow trajectories show upward plenum turning toward the fan stack, but external ambient streamlines leak outside the domain boundaries.</em>
</p>

<p align="center">
  <img src="../../images/simulation_visualizations/flowsim_run2_internal_trajectories_midplane.png" width="48%" alt="Run 2 Midplane"/>
  <img src="../../images/simulation_visualizations/flowsim_run2_internal_trajectories_closeup.png" width="48%" alt="Run 2 Closeup"/>
</p>
<p align="center">
  <em>Run 2 (<code>Dry_air_simulation_1</code>, Internal mode): Confined internal airflow through the 9 inlet louvres, porous fill block, 14-blade drift eliminator, lower plenum recirculation eddy, and stationary axial fan blades.</em>
</p>

- **Engineering Insights from Run 2:**
  1. Air spreads reasonably uniformly horizontally across the porous fill height (`600 mm`) after passing the `-35°` louvres.
  2. A distinct **recirculation vortex forms in the lower-right corner of the outlet plenum** (`Z ≈ 484–620 mm`), indicating a low-velocity dead zone below the fill exit.
  3. Flow accelerates sharply through the `Ø350 mm` fan stack and exhibits swirl/backflow around the stationary fan blades (`2.19%` outlet vortex warning), highlighting why future runs should model fan rotation or a fan curve BC.
- **Unrun Simulations:** Temperature distribution, humidity/evaporation, droplet carryover (Particle Study), and Ansys Fluent runs are **not yet available**.
