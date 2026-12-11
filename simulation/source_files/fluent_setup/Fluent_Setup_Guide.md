# Ansys Fluent setup: cross-flow cooling tower test rig

Status: setup instructions only. Nothing here has been run in Fluent. Resistance values are hand estimates.

## 1. Geometry (Fluent_Air_Domain.step, units mm)
Six bodies: inlet, fill, gap, drift eliminator, plenum, stack. +X is air flow, +Z is up.
- Open in SpaceClaim or Discovery and apply **Share Topology**.
- Check the body names after import and rename if needed.
- Named selections: `air_inlet` (face at x = 0), `air_outlet` (top of stack), `water_surface` (plenum floor), `walls` (all other outer faces). Leave shared faces as interior.
- The fan, louvres, baffles and sticks are deliberately left out.

## 2. Mesh
Poly-hexcore, 10-15 mm in fill and drift zones, 20 mm elsewhere, 5 boundary layers on walls.
Aim for 0.3-0.6 million cells (check your licence limit). Minimum orthogonal quality above 0.15.

## 3. Stage A: dry air flow (do this first)
- Pressure-based, steady, gravity -9.81 m/s2 in Z.
- Realizable k-epsilon, standard wall functions. Air density 1.15 kg/m3.
- `fill_zone` porous, inertial resistance C2 (1/m): X = 8, Y = 8, Z = 25. Viscous resistance 0.
- `drift_zone` porous: X = 25, Y = 1000, Z = 1000 (assumes loss coefficient 2 and straightened flow).
- `air_inlet`: velocity inlet, turbulence intensity 5 %, hydraulic diameter 0.48 m.
- `air_outlet`: pressure outlet, 0 Pa gauge. Walls: no slip.
- Coupled scheme, second order. Residuals below 1e-4 and a steady pressure-drop monitor.

| Face velocity (m/s) | Air mass flow (kg/s) | Mean stack velocity (m/s) | Hand estimate, fill pressure drop (Pa) |
|---|---|---|---|
| 1.0 | 0.276 | 2.49 | 1.4 |
| 1.5 | 0.414 | 3.74 | 3.1 |
| 2.0 | 0.552 | 4.99 | 5.5 |
| 2.5 | 0.690 | 6.24 | 8.6 |

The fill drop in Fluent should be close to the last column, because it comes from the same C2 value.
That confirms the input was applied; it does not validate it. Replace C2 with a value fitted to your manometer readings.

## 4. Stage B: water and evaporation (indicative only)
- Energy on. Species transport: mixture of water vapour and air, no reactions.
- Inlet: 303 K, H2O mass fraction 0.0184 (30 C, 70 % RH; use your measured values).
- DPM: interaction with continuous phase on, unsteady tracking off, gravity on.
- Particle type droplet, water-liquid to h2o. Check vaporisation and boiling temperatures.
- Injection: surface or file injection over a 300 x 400 mm plane at z = 1220, velocity 0.2 m/s downward,
  diameter 3 mm (assumed), temperature 318 K, total flow 0.25 kg/s (about 15 L/min).
- DPM boundary condition: escape at `water_surface` and outlet, reflect at walls.
- Report: mass-weighted outlet air temperature and H2O fraction; escaped droplet temperature at `water_surface`.

## 5. Main limitation
Droplets in a porous zone fall straight past the sticks. Water film, splashing and wetting on jute are not
modelled, so Stage B will likely under-predict cooling. Do not report it as the performance of jute stick fill.
For that you need measured Merkel number data from the rig, then a calibrated source term (UDF).

## 6. Checks before reporting
- Three meshes (coarse, medium, fine); pressure drop change below about 3 % between the last two.
- Mass and energy imbalance below 0.5 %.
- Useful figures: velocity contour and vectors on the y = 0 plane, pressure along X, velocity on the fill inlet face.

## 7. Water-side results
Range = Tw,in - Tw,out. Approach = Tw,out - Twb,in. Effectiveness = Range / (Range + Approach).
