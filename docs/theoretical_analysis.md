# Theoretical Analysis: Heat, Mass Transfer & Aerodynamics

All governing equations below are implemented reproducibly in [`analysis/calculations/cooling_tower_performance.py`](../analysis/calculations/cooling_tower_performance.py).

---

## 1. Cooling Tower Performance Metrics

Let $T_{w,in}$ and $T_{w,out}$ be the hot and cold water temperatures ($^\circ\text{C}$), $T_{wb,in}$ the inlet air wet-bulb temperature ($^\circ\text{C}$), $\dot{m}_w$ the water mass flow rate ($\text{kg/s}$), $\dot{m}_a$ the dry-air mass flow rate ($\text{kg/s}$), and $c_{p,w} = 4.186\;\text{kJ/(kg}\cdot\text{K)}$ the specific heat of liquid water.

| Metric | Equation | Physical Meaning |
|---|---|---|
| **Cooling Range** | $R = T_{w,in} - T_{w,out}$ | Total water temperature drop across the fill |
| **Approach** | $A = T_{w,out} - T_{wb,in}$ | Closeness of outlet water to the thermodynamic wet-bulb limit |
| **Effectiveness** | $\varepsilon = \dfrac{R}{R + A} = \dfrac{T_{w,in} - T_{w,out}}{T_{w,in} - T_{wb,in}}$ | Fraction of maximum theoretically possible cooling achieved |
| **Water-Side Heat Rejection** | $\dot{Q}_w = \dot{m}_w c_{p,w} (T_{w,in} - T_{w,out})$ | Thermal power rejected from circulating water ($\text{kW}$) |
| **Liquid-to-Gas Ratio** | $L/G = \dfrac{\dot{m}_w}{\dot{m}_a}$ | Mass flow ratio governing the operating line slope |
| **Evaporation Loss** | $\dot{m}_e = \dot{m}_a (\omega_{out} - \omega_{in})$ | Make-up water required due to evaporative mass transfer |

---

## 2. Psychrometric Relations (1 atm = 101.325 kPa)

Using the Magnus–Tetens saturation pressure correlation for water ($0\text{–}60^\circ\text{C}$):

$$p_{vs}(T) = 0.61078 \exp\left(\frac{17.27\,T}{T + 237.3}\right)\;\text{[kPa]}$$

Humidity ratio $\omega$ ($\text{kg water / kg dry air}$) and moist-air specific enthalpy $h_a$ ($\text{kJ / kg dry air}$):

$$\omega = 0.621945\,\frac{\phi\,p_{vs}(T)}{p_{\text{atm}} - \phi\,p_{vs}(T)}, \qquad h_a = 1.006\,T + \omega\,(2501 + 1.86\,T)$$

where $\phi \in [0, 1]$ is relative humidity ($\phi = 1.0$ yields saturated air enthalpy $h_s(T_w)$ at local water temperature $T_w$).

---

## 3. Merkel Enthalpy-Potential Method ($KaV/L$)

The **Merkel number** quantifies the mass-transfer difficulty / fill capability independent of tower size:

$$\frac{KaV}{L} = \int_{T_{w,out}}^{T_{w,in}} \frac{c_{p,w}\,dT_w}{h_s(T_w) - h_a}$$

For rapid baseline evaluation, the **four-point Chebyshev numerical integration** evaluates the integrand at $T_w = T_{w,out} + \{0.1,\,0.4,\,0.6,\,0.9\}\,R$:

$$\frac{KaV}{L} \approx \frac{c_{p,w}\,R}{4}\sum_{i=1}^{4}\frac{1}{h_{s,i} - h_{a,i}}$$

Measured $KaV/L$ values across multiple operating runs are correlated in the standard power-law form:

$$\frac{KaV}{L} = c\,(L/G)^{-n}$$

*Note on cross-flow geometry:* In a true cross-flow tower, air enthalpy varies in $X$ while water temperature varies in $Z$. A 2D cross-flow finite-difference integration (using the same steady-state test data) will be paired with the 4-point Chebyshev baseline once experimental measurements are collected.

---

## 4. Heater Thermal Limit & Analytical Design Envelope

With `2 × 4.5 kW = 9.0 kW` electric immersion heaters, steady-state water-side heat input caps the maximum achievable cooling range before tank/pipe losses:

$$R_{\max} = \frac{\dot{Q}_{\text{heater}}}{\dot{m}_w\,c_{p,w}}$$

- At `10 L/min` (`0.167 kg/s`): $R_{\max} \approx 12.9\text{ K}$
- At `20 L/min` (`0.333 kg/s`): $R_{\max} \approx 6.5\text{ K}$
- At `30 L/min` (`0.500 kg/s`): $R_{\max} \approx 4.3\text{ K}$

Because cooling ranges at higher water flow rates are only a few Kelvin, temperature probes (`TI-1`, `TI-2`) require calibrated accuracy of **`±0.1 K` or better**.

![Analytical Heater Limit and Illustrative Merkel Driving Force](../analysis/performance_analysis/heater_limit_and_merkel_illustrative.png)

*Figure: Left — steady-state cooling range envelope under the 9 kW heater limit. Right — illustrative 4-point Chebyshev enthalpy driving force ($KaV/L \approx 0.27$ at $L/G = 0.81$ assuming $T_{w,in}=45^\circ\text{C}$, $T_{w,out}=39^\circ\text{C}$, ambient $30^\circ\text{C}$ / $70\%$ RH). Pre-experimental planning calculation only.*

---

## 5. Air-Side Porous Pressure Drop Formulation

To evaluate fill airflow resistance without meshing 230 individual sticks in baseline CFD, the fill is treated as an orthotropic/unidirectional **porous medium**.

1. **Inertial Darcy–Forchheimer hand-calculation baseline** (assumed inertial factor $C_2 = 8\text{ m}^{-1}$, fill depth $L = 0.30\text{ m}$, $\rho = 1.15\text{ kg/m}^3$):

$$\Delta P_{\text{fill}} = C_2\,L\cdot \frac{1}{2}\rho V_{\text{face}}^2$$

| Face Velocity (m/s) | Air Mass Flow (kg/s) | Mean Stack Velocity (m/s) | Analytical Fill $\Delta P$ (Pa) |
|---|---|---|---|
| `1.0` | `0.276` | `2.49` | `1.4` |
| `1.5` | `0.414` | `3.74` | `3.1` |
| `2.0` | `0.552` | `4.99` | `5.5` |
| `2.5` | `0.690` | `6.24` | `8.6` |

2. **Conversion to SolidWorks Flow Simulation (`Dependency on velocity`):**  
   SolidWorks computes $k = (A\,V + B)/\rho$, giving $\Delta P / L = A V^2 + B V$. Setting $B = 0$ yields $A = \frac{1}{2}\rho C_2 = 4.6\;\text{kg/m}^4$ along $X$ for the fill (`Porosity = 0.914`), and $A = 14.375\;\text{kg/m}^4$ for a drift eliminator loss coefficient $K \approx 2$ over $L = 0.08\text{ m}$.
