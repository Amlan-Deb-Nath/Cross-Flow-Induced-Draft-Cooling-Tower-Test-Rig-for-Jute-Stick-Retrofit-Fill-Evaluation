# Analytical Design Envelope (Pre-Experimental Planning Calculations)

> **Important:** Every number in this section comes from analytical hand calculations and [`cooling_tower_performance.py`](cooling_tower_performance.py) using assumed conditions. **No experimental measurements have been collected yet.**

---

## 1. Illustrative Worked Example
- **Assumed ambient air:** `30 °C` dry-bulb, `70%` RH (`T_wb ≈ 25.5 °C`, `h_in = 78.20 kJ/kg dry air`)
- **Assumed airflow:** `1.5 m/s` face velocity across `0.24 m²` (`ρ = 1.15 kg/m³`) → `m_a = 0.414 kg/s`
- **Assumed water flow & temperatures:** `20 L/min` (`0.333 kg/s`), `T_w,in = 45 °C`, assumed `T_w,out = 39 °C`
- **Calculated outputs:**
  - `L/G = 0.81`
  - Range `R = 6.0 K`, Approach `A = 13.5 K`, Effectiveness `ε = 0.31`
  - Heat rejected `Q = 8.37 kW` (within the `9.0 kW` heater limit)
  - 4-point Chebyshev enthalpy differences: `[82.5, 91.8, 98.7, 110.5] kJ/kg` → **`KaV/L ≈ 0.265` (`~0.27`)**

## 2. Heater-Limited Operating Envelope (`9.0 kW`)
See [`../performance_analysis/analytical_operating_envelope.csv`](../performance_analysis/analytical_operating_envelope.csv) and [`../performance_analysis/heater_limit_and_merkel_illustrative.png`](../performance_analysis/heater_limit_and_merkel_illustrative.png).
