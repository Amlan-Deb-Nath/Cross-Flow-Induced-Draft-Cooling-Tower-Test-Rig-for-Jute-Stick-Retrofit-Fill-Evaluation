# Experimental Setup & Commissioning Guide (Proposed)

> **Status:** Proposed laboratory setup guide.

---

## 1. Required Instrumentation & Calibration Targets

| Instrument | Tag | Range / Resolution Target | Calibration Check |
|---|---|---|---|
| **Water Temperature Probes** | `TI-1`, `TI-2` | `0–80 °C`, **`±0.1 K` or better** | Two-point / ice-bath & heated-bath comparison against reference thermometer |
| **Air Psychrometric Sensors** | `DBT1/WBT1`, `DBT2/WBT2` | `10–60 °C`, `±0.2 K` / `±2% RH` | Cross-check inlet & outlet sensors side-by-side in stagnant room air |
| **Water Flow Meter** | `FI` (Rotameter) | `5–35 L/min` | Timed bucket-and-scale gravimetric calibration across `10–30 L/min` |
| **Differential Pressure Gauge** | `PDI` (Micromanometer) | `0–250 Pa`, **`0.1–0.5 Pa` resolution** | Zero-check before every run; static taps flush with duct wall upstream/downstream of cassette |
| **Air Velocity Anemometer** | `AI` | `0.5–10 m/s` | Multi-point grid traverse across fill inlet face (`400 × 600 mm`) & fan stack |
| **Power Meter** | `JI` | `0–1000 W` (fan/pump) | Verify voltage, current, and power factor at each fan speed setting |
| **Make-Up Water Measurement** | Make-up tank / scale | `±10 g` | Measure mass added to maintain constant cold-basin water level |

---

## 2. Commissioning Sequence (Before Comparative Testing)
1. **Electrical & Hydrostatic Safety Check:** Verify RCD trip, earth continuity, heater low-water interlock, and leak-free joints in tank, basin, and piping.
2. **Water Distribution Leveling:** Run pump at `10, 20, 30 L/min` with empty cassette and visually verify uniform dripping across all `48` basin holes.
3. **Empty-Cassette Baseline:** Measure empty-rig $\Delta P$, inlet velocity uniformity across a `3 × 4` face grid, and fan speed vs. face velocity (`1.0–2.5 m/s`).
4. **Cassette Edge-Seal Verification:** Smoke or tuft check around cassette rails (`X = 100–400 mm`) to confirm negligible air bypass.
