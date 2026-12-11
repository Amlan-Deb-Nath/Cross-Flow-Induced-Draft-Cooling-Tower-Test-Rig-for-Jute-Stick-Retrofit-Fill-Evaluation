# Experimental Methodology (Proposed)

> **Status:** Proposed laboratory methodology. No physical rig fabrication or experimental testing has been performed yet.

---

## 1. Test Categories
1. **Material Screening (Coupon Level):** Measure water absorption (% mass gain over 24 h / 7 days), dimensional swelling (% diameter/thickness change), surface wetting uniformity, particulate leaching into water, and biological resistance of treated vs. untreated jute-stick specimens.
2. **Water Distribution Check:** Inspect uniformity of dripping from the `48 × Ø6 mm` perforated distribution basin across `10–30 L/min`, ensuring the basin is level and dry patches are minimized.
3. **Empty-Cassette & Dry-Air Calibration:** Measure background rig pressure drop without fill, then measure dry fill $\Delta P$ across `1.0–2.5 m/s` face velocity to calibrate the CFD porous resistance parameter $A_X$.
4. **Thermal Performance Matrix (Wet Operation):** Evaluate cooling range, approach, effectiveness, heat rejection, Merkel number ($KaV/L$), evaporation loss, and wet-fill $\Delta P$ across matched operating points.
5. **Reference Benchmarking & Durability:** Test a conventional PVC fill (and/or matched parallel-plate reference) inside the exact same `300 × 400 × 600 mm` cassette under identical $L/G$ conditions, and inspect jute sticks after repeated wetting/drying cycles.

---

## 2. Proposed Operating Variables

| Variable | Proposed Test Range | Control Mechanism |
|---|---|---|
| **Fill Media** | Jute stick-based fill vs. conventional PVC reference | Interchangeable `300 × 400 × 600 mm` cassette |
| **Water Flow Rate** | `10, 15, 20, 25, 30 L/min` *(or `10–20 L/min` for larger temperature ranges)* | Flow-control valve (`V1`), bypass valve (`V2`), rotameter (`FI`) |
| **Air Face Velocity** | `1.0, 1.5, 2.0, 2.5 m/s` | Variable-speed axial fan controller + anemometer traverse (`AI`) |
| **Hot Water Inlet Temp** | `40–50 °C` (subject to `9.0 kW` heater cap) | `2 × 4.5 kW` immersion heaters with thermostat (`TC`) |
| **Ambient Air Conditions** | Uncontrolled lab ambient (recorded continuously) | Dry-bulb and wet-bulb / RH sensors (`DBT1/WBT1`) |

---

## 3. Instrumentation & Uncertainty Controls
![Experimental Instrumentation Plan](../images/generated_diagrams/experimental_instrumentation_layout.png)

- **Calibration & Accuracy:** Water temperature sensors (`TI-1`, `TI-2`) calibrated to **`±0.1 K` or better** because temperature ranges at high water flow are small (`4.3–6.5 K`). Differential pressure gauge (`PDI`) must resolve single-digit Pascals (`1–15 Pa`).
- **Steady-State Criterion:** Wait until all temperatures drift by **`< 0.1 K` over 5 minutes**, then log continuously for **10 minutes**.
- **Repeatability:** Conduct at least **3 independent repeats** per operating point and report mean $\pm$ expanded uncertainty.
- **Energy Balance Gate:** Verify agreement between water-side heat rejection ($\dot{Q}_w$) and air-side enthalpy gain ($\dot{Q}_a = \dot{m}_a(h_{a,out}-h_{a,in})$) within **5–10%** before accepting a run.
