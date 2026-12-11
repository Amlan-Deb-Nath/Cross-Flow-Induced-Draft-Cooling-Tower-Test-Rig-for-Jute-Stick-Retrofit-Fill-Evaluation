# Performance Evaluation & Retrofit Criteria

## 1. Quantitative Comparison Framework
Jute stick-based fill and conventional PVC fill will be evaluated side by side inside the same removable cassette (`300 × 400 × 600 mm`) under matched $L/G$ ratios using four core criteria:

1. **Thermal Effectiveness & Merkel Characteristic ($KaV/L$ vs. $L/G$):**  
   Fit $KaV/L = c\,(L/G)^{-n}$ for both fills. A higher $KaV/L$ at the same $L/G$ indicates greater mass-transfer capability per unit fill volume.
2. **Air-Side Hydraulic Penalty ($\Delta P$ and Specific Fan Power):**  
   Measure fill pressure drop $\Delta P_{\text{fill}}$ across face velocities `1.0–2.5 m/s` and electrical fan power (`JI`) to compute Specific Fan Power ($\text{SFP} = P_{\text{fan}} / \dot{V}_a$) and a thermal-hydraulic figure of merit ($\dot{Q}_w / P_{\text{fan}}$).
3. **Water Conservation & Drift Loss:**  
   Track make-up water ($\dot{m}_e$) via basin level/weighing and compare against air-side psychrometric moisture gain $\dot{m}_a(\omega_{out}-\omega_{in})$ to detect drift carryover or leakage.
4. **Wet Durability & Retrofit Viability:**  
   Monitor mass absorption, swelling (% change in cross-section/gap), particulate shedding, biological fouling, and repeatability of $KaV/L$ across multi-day test cycles.

---

## 2. Acceptance & Honest Reporting Principles
- **No Pre-Assumed Winner:** If jute-stick fill exhibits higher pressure drop, lower $KaV/L$ (due to lower specific surface area `~34.5 m²/m³` vs. commercial film fills), or rapid wet degradation, those negative findings are equally valuable research outcomes that guide geometric optimization (e.g., tighter spacing) or surface treatment.
- **Fair Geometric Attribution:** When comparing a crossed-stick lattice against commercial PVC corrugated film fill, differences in specific surface area ($a_v$) and voidage ($\varepsilon$) must be reported alongside material differences so geometric effects are not misattributed solely to material chemistry.
- **Data Logging Template:** Structured experimental data will be recorded using [`analysis/experimental_data/experimental_log_template.csv`](../analysis/experimental_data/experimental_log_template.csv).
