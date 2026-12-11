# Laboratory Testing Procedure (Proposed)

> **Status:** Proposed experimental test protocol.

---

## 1. Test Matrix
1. **Dry-Air Resistance Tests (Pump OFF):**
   - Insert dry jute-stick cassette; record `PDI` ($\Delta P_{\text{fill}}$), `AI` face velocity traverse, and `JI` fan power at `1.0, 1.5, 2.0, 2.5 m/s`.
   - Repeat with wet-drained jute-stick fill and with the PVC reference cassette.
2. **Wet Thermal Performance Matrix (Pump & Heaters ON):**
   - **Fixed:** Cassette envelope (`300 × 400 × 600 mm`), inlet louvres, drift eliminator, distribution basin.
   - **Controlled variables:**
     - Water flow rate: `10, 15, 20, 25, 30 L/min` (staying within `9 kW` heater range limit).
     - Air face velocity: `1.0, 1.5, 2.0, 2.5 m/s`.
     - Hot water inlet temperature (`TI-1`): `40 °C`, `45 °C`, `50 °C`.
   - **Repeats:** Minimum **`3` independent runs** per test condition.

---

## 2. Step-by-Step Run Protocol
1. Fill tank and cold basin; record dry-bulb & wet-bulb ambient conditions (`DBT1`, `WBT1`).
2. Set water flow using `V1` and `V2` (`FI`); switch on immersion heaters (`TC`) to reach target `TI-1`.
3. Set axial fan speed (`AI`) to desired face velocity.
4. **Wait for Steady State:** Monitor `TI-1`, `TI-2`, `DBT2`, `WBT2` until all vary by **`< 0.1 K` over 5 consecutive minutes**.
5. **Data Logging:** Log all sensors (`TI-1`, `TI-2`, `DBT1/WBT1`, `DBT2/WBT2`, `FI`, `PDI`, `AI`, `JI`, make-up mass) for **10 minutes** into [`analysis/experimental_data/experimental_log_template.csv`](../analysis/experimental_data/experimental_log_template.csv).
6. **Heat-Balance Gate:** Check $|\dot{Q}_w - \dot{Q}_a| / \dot{Q}_w \le 5\text{–}10\%$. If energy imbalance exceeds `10%`, inspect sensor calibration, air bypass, or pipe heat loss before accepting data.
7. **Post-Test Durability Check:** Inspect jute sticks for swelling, sagging, fungal growth, or loose fibres, and measure wet mass gain.
