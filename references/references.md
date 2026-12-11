# References & Engineering Standards

The following standards, textbooks, and project technical documents form the engineering basis for this proposal. No proprietary text from ASHRAE publications is reproduced in this repository; equations are standard textbook formulations documented in [`docs/theoretical_analysis.md`](../docs/theoretical_analysis.md).

## 1. Cooling Tower Standards & Test Codes
1. **CTI ATC-105** — *Acceptance Test Code for Water Cooling Towers* (Cooling Technology Institute). Referenced for steady-state testing tolerances, water/air instrumentation guidelines, and thermal performance evaluation.
2. **ASHRAE Standard 20 / ASHRAE Handbook — HVAC Systems and Equipment** — Chapter on *Cooling Towers* (cross-flow and induced-draft configurations, drift eliminators, fill characteristics, and psychrometric heat rejection).
3. **ASME PTC 23** — *Atmospheric Water Cooling Equipment* (Performance Test Code for energy balance and measurement uncertainty).

## 2. Heat & Mass Transfer and Merkel Theory
4. **Merkel, F. (1925).** *Verdunstungskühlung* (Evaporative Cooling), VDI Forschungsarbeiten, No. 275. (Original enthalpy-potential formulation for $KaV/L$).
5. **Kloppers, J. C., & Kröger, D. G. (2005).** *A critical investigation into the heat and mass transfer analysis of counterflow wet-cooling towers*, International Journal of Heat and Mass Transfer, 48(3–4), 765–777. (Chebyshev numerical integration and Merkel/Poppe comparison).
6. **Kröger, D. G. (2004).** *Air-Cooled Heat Exchangers and Cooling Towers*, PennWell Books. (Porous loss coefficients, drift eliminator pressure drop, and fill packing correlations).

## 3. Psychrometrics & CFD Modeling
7. **ASHRAE Handbook — Fundamentals** — Chapter on *Psychrometrics* (moist-air enthalpy, saturation vapor pressure, humidity ratio, and wet-bulb temperature relationships).
8. **Dassault Systèmes (2025).** *SOLIDWORKS Flow Simulation Technical Reference* — Porous Media modeling (`Dependency on velocity` formulation, $k = (AV + B)/\rho$, and internal/external fluid domains).
9. **ANSYS Inc.** *Ansys Fluent Theory Guide* — Porous Media momentum source terms (inertial resistance factor $C_2$) and Discrete Phase Model (DPM) droplet tracking.

## 4. Internal Project Technical Files
10. Parametric CAD source: [`design/CAD/cooling_tower_model.py`](../design/CAD/cooling_tower_model.py)
11. Analytical performance & heater-limit model: [`analysis/calculations/cooling_tower_performance.py`](../analysis/calculations/cooling_tower_performance.py)
12. Simulation setup & diagnostic logs: [`simulation/simulation_notes.md`](../simulation/simulation_notes.md)
