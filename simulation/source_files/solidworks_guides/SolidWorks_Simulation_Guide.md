# SolidWorks Simulation Step-by-Step Guide: Cross-Flow Induced-Draft Cooling Tower Test Rig

**Project:** Design and Development of a Cross-Flow Induced Draft Cooling Tower Test Rig for Performance Evaluation of Jute Stick Fill as a Retrofit Material  
**Status:** Step-by-step setup guide based on the CAD geometry and proposed starting values in this folder. Not yet run in SolidWorks; porous resistance parameters must be calibrated against physical micromanometer measurements.

---

## 1. Before You Start: Which CAD File to Open

Two SolidWorks assembly files exist in this folder:

1. **`Cooling_Tower_Test_Rig (1).SLDASM`** — The complete 36-part mechanical CAD assembly (frame, 230 individual Ø10 mm jute sticks, 14 chevron drift-eliminator blades, 9 inlet louvres, acrylic panels, pipes, valves, pump, hot water tank, heaters, rotameter, sensors, and axial fan).
2. **`SolidWorks_FlowSim_Simplified.SLDASM`** — A CFD-ready simplified assembly (matching `SolidWorks_FlowSim_Simplified.step`) containing **3 watertight solid bodies**:
   - `Casing_shell` (`X: 0–900 mm`, `Y: -220..220 mm`, `Z: 479–1565 mm`, 5 mm wall thickness, Ø350 mm fan stack bore centered at `X = 680, Y = 0`)
   - `Fill_porous_block` (`X: 100–400 mm`, `Y: -200..200 mm`, `Z: 620–1220 mm`; depth `0.30 m`, face area `0.24 m²`, void fraction `0.914`)
   - `Drift_eliminator_porous_block` (`X: 420–500 mm`, `Y: -200..200 mm`, `Z: 620–1220 mm`; depth `0.08 m`)

### Why you should NOT run Flow Simulation directly on `Cooling_Tower_Test_Rig (1).SLDASM`
- Meshing 230 individual cylindrical sticks, 14 thin chevron blades, fan blades, and piping requires millions of cells and will stall or fail on a normal PC.
- The full rig assembly has open frame gaps and unsealed clearances around the fill cassette, so it is not watertight for an internal fluid domain.
- **Use `SolidWorks_FlowSim_Simplified.SLDASM` for CFD (Studies 1 and 2)**, and **use `Cooling_Tower_Test_Rig (1).SLDASM` for Structural FEA (Study 3)**.

*(Note on folder documentation: [`docs/problem_statement.md`](../../../docs/problem_statement.md) documents earlier concept notes, while [`Cooling_Tower_Test_Rig (1).SLDASM`](../../../design/CAD/full_rig/Cooling_Tower_Test_Rig%20(1).SLDASM), [`cooling_tower_model.py`](../../../design/CAD/cooling_tower_model.py), [`Fig1_CAD_Model.png`](../../../images/project_images/Fig1_CAD_Model.png), [`Fig3_Dimensioned_Drawing.png`](../../../images/project_images/Fig3_Dimensioned_Drawing.png), and [`docs/design_methodology.md`](../../../docs/design_methodology.md) correspond to the rectangular crossed-stick test rig used in this guide.)*

---

## 2. What SolidWorks Can and Cannot Simulate

As documented in [`docs/simulation_methodology.md`](../../../docs/simulation_methodology.md):

| Study | Purpose | File to Open | SolidWorks Tool |
|---|---|---|---|
| **Study 1 (Main)** | Dry airflow, velocity distribution, plenum dead zones, fill pressure drop ($\Delta P$) | `SolidWorks_FlowSim_Simplified.SLDASM` | Flow Simulation |
| **Study 2 (Optional)** | Water droplet trajectories / carryover toward drift eliminator | `SolidWorks_FlowSim_Simplified.SLDASM` | Flow Simulation → Particle Studies |
| **Study 3 (Optional)** | Frame deflection and Factor of Safety under water/equipment loads | `Cooling_Tower_Test_Rig (1).SLDASM` | SolidWorks Simulation (Static) |

> **Important Limitation:** SolidWorks Flow Simulation does **not** model wetted water films on the jute sticks, splashing, or coupled evaporative heat and mass transfer. Obtain thermal performance ($KaV/L$, Range, Approach, Effectiveness) from experimental measurements and the Merkel method in [`docs/theoretical_analysis.md`](../../../docs/theoretical_analysis.md).

---

## 3. Study 1: Dry Air Flow & Pressure Drop (Step-by-Step)

### Coordinate System Check
From `cooling_tower_model.py` and `SolidWorks_FlowSim_Simplified.step`:
- **`+X`:** Airflow direction (`0` to `900 mm`)
- **`Y`:** Width (`-220` to `+220 mm`)
- **`+Z`:** Vertical UP (`479` to `1565 mm`, toward the fan stack outlet)

Always check the **coordinate triad** in the bottom-left corner of the SolidWorks viewport after opening the assembly, because SolidWorks default camera views treat `Y` as up whereas STEP imports preserve `+Z` as up.

---

### Step 1: Enable Flow Simulation
1. Open `SolidWorks_FlowSim_Simplified.SLDASM` in SolidWorks.
2. Go to **Tools → Add-Ins**, check **SOLIDWORKS Flow Simulation**, and click **OK**.
3. Open the **Flow Simulation** tab in the CommandManager.

*(Optional: If you ever regenerate a simplified assembly from `Cooling_Tower_Test_Rig (1).SLDASM`, create a new Configuration, suppress the frame, supports, tank, heaters, pump, piping, valves, rotameter, sensors, control panel, fan, motor, louvres, individual sticks, and chevron blades, seal any casing gaps, and insert solid rectangular blocks for the fill and drift eliminator.)*

---

### Step 2: Seal the Openings with Lids
`Casing_shell` is open at the rectangular air inlet (`X = 0`) and at the circular fan stack exit (`Z = 1565 mm`). Internal Flow Simulation requires both openings to be capped with lids.

1. On the **Flow Simulation** tab, click **Tools → Create Lids** (or **Create Lids** on the ribbon).
2. Click the **planar rectangular rim face at the air inlet** (`X = 0`).
3. Click the **planar circular top rim face of the fan stack** (`Z = 1565 mm`).
4. Click the green checkmark (**OK**). SolidWorks adds two thin lid components.
5. Click **Tools → Flow Simulation → Tools → Check Geometry** → **Check** and verify that **Fluid Volume > 0** (confirming a watertight internal cavity).

---

### Step 3: Run the Project Wizard
1. Click **Wizard** on the Flow Simulation tab.
2. **Project Name:** Enter `Dry_Air_1.5ms` → **Next**.
3. **Unit System:** Select **SI (m-kg-s)** (optionally customize Pressure to `Pa` and Temperature to `°C`) → **Next**.
4. **Analysis Type:**
   - Choose **Internal**.
   - Leave *Heat conduction in solids* **unchecked** (Study 1 is isothermal dry air).
   - Check **Gravity** and set **Z = `-9.81 m/s²`** (confirm `+Z` points up on your viewport triad) → **Next**.
5. **Default Fluid:** Expand **Gases**, double-click **Air** to add it to *Project Fluids*. Leave *Flow Type* as **Laminar and Turbulent** → **Next**.
6. **Wall Conditions:** Keep default adiabatic smooth walls → **Next**.
7. **Initial Conditions:** Set pressure to `101325 Pa` and temperature to `30 °C` (matches the worked example in the project docs) → **Finish**.

---

### Step 4: Define Porous Media in the Engineering Database

The hand calculations in `Project_Explanation_and_SolidWorks_Simulation.md` and `Fluent_Setup_Guide.md` use an inertial loss relation:

$$\frac{\Delta P}{L} = C_2 \cdot \frac{1}{2}\rho V^2$$

In SolidWorks Flow Simulation, when you choose **Dependency on velocity** in the Engineering Database, the porous resistance coefficient is:

$$k = \frac{A \cdot V + B}{\rho} \quad \Longrightarrow \quad \frac{\Delta P}{L} = k \rho V = A V^2 + B V$$

Matching these two expressions with $\rho = 1.15\text{ kg/m}^3$ and $B = 0$ gives **$A = \frac{1}{2}\rho C_2$**:

1. Open **Tools → Flow Simulation → Tools → Engineering Database**.
2. Go to **Porous Media → User Defined** → click **New Item**.
3. Create **`Jute_Stick_Fill`** (assumed starting values from `C2 = 8, 8, 25 1/m` in `Fluent_Setup_Guide.md`):
   - **Porosity:** `0.914`
   - **Permeability Type:** **Orthotropic** *(or **Unidirectional** along X if treating flow as strictly 1D across the fill)*
   - **Resistance Calculation Formula:** **Dependency on velocity**
   - **X direction** ($C_{2,X} = 8\text{ m}^{-1}$): $A = 4.6\text{ kg/m}^4$, $B = 0\text{ kg/(s}\cdot\text{m}^3)$
   - **Y direction** ($C_{2,Y} = 8\text{ m}^{-1}$): $A = 4.6\text{ kg/m}^4$ *(or a large value such as `500` if blocking cross-flow)*, $B = 0$
   - **Z direction** ($C_{2,Z} = 25\text{ m}^{-1}$): $A = 14.375\text{ kg/m}^4$, $B = 0$
   - Click **Save**.
4. Create **`Drift_Eliminator`** (assumed loss coefficient $K \approx 2$ over $L = 0.08\text{ m}$, giving $C_{2,X} = 25\text{ m}^{-1}$; $C_{2,Y} = C_{2,Z} = 1000\text{ m}^{-1}$):
   - **Porosity:** `0.89` *(approximate open fraction from 14 × 3 mm blades across 400 mm)*
   - **Permeability Type:** **Unidirectional** along X *(or **Orthotropic**)*
   - **Resistance Calculation Formula:** **Dependency on velocity**
   - **X direction:** $A = 14.375\text{ kg/m}^4$, $B = 0$
   - **Y & Z directions** *(if using Orthotropic)*: $A = 575\text{ kg/m}^4$, $B = 0$
   - Click **Save** and close the Engineering Database.

*(Verify exact field labels in your installed SolidWorks version's Engineering Database window.)*

---

### Step 5: Assign Porous Media to the CAD Blocks
1. In the **Flow Simulation analysis tree**, right-click **Porous Media → Insert Porous Medium**.
2. Using the flyout FeatureManager tree, select **`Fill_porous_block`** (the solid body/component, not a single face).
3. Select **`Jute_Stick_Fill`** and set *Coordinate System* to **Global Coordinate System** (verify X aligns with airflow) → **OK**.
4. Repeat **Insert Porous Medium** for **`Drift_eliminator_porous_block`** using **`Drift_Eliminator`**.

---

### Step 6: Apply Boundary Conditions
1. **Air Inlet:**
   - Right-click **Boundary Conditions → Insert Boundary Condition**.
   - Right-click the **Air Inlet Lid** (`X = 0`) → **Select Other** → pick the **inner face** touching the fluid inside the tower.
   - Set Type to **Inlet Velocity** (normal to face): **`1.5 m/s`** (later clone the project for `1.0`, `2.0`, and `2.5 m/s`).
   - Under Turbulence, set Intensity = **`5 %`** and Hydraulic Diameter = **`0.48 m`**.
   - Temperature: **`30 °C`** → **OK**.
2. **Air Outlet:**
   - Right-click **Boundary Conditions → Insert Boundary Condition**.
   - Use **Select Other** on the **Fan Stack Lid** (`Z = 1565 mm`) to pick its **inner face**.
   - Set Type to **Environment Pressure** (`101325 Pa`, `30 °C`) → **OK**.

*(Alternative: set Inlet to Environment Pressure and Outlet to a **Fan** boundary condition once you have the fan curve for the Ø350 mm axial fan.)*

---

### Step 7: Insert Goals (Convergence & Data Extraction)
1. **Global Goals:** Right-click **Goals → Insert Global Goals** → check **Static Pressure (Av)** and **Velocity (Av)** → **OK**.
2. **Inlet & Outlet Surface Goals:**
   - Insert a **Surface Goal** on the **Inlet Lid inner face** (Static Pressure Av, Mass Flow Rate, Velocity Av).
   - Insert a **Surface Goal** on the **Fan Stack Lid inner face** (Static Pressure Av, Mass Flow Rate, Velocity Av).
3. **Fill Pressure Drop Goals:**
   - In the CAD FeatureManager, create two Reference Planes (**Insert → Reference Geometry → Plane**):
     - `Plane_Before_Fill` at `X = 90 mm`
     - `Plane_After_Fill` at `X = 410 mm`
   - Create **Surface Goals** for **Static Pressure (Av)** on both planes (or evaluate Static Pressure on the front/back fill faces in post-processing if your SolidWorks version restricts Surface Goals on reference planes).
   - Right-click **Goals → Insert Equation Goal**: `{SG Static Pressure Before Fill} - {SG Static Pressure After Fill}` to track $\Delta P_{\text{fill}}$.

---

### Step 8: Mesh & Mesh-Independence Check
1. Right-click **Mesh → Global Mesh** → choose **Automatic**, **Level of initial mesh: `4`**.
2. Right-click **Mesh → Insert Local Mesh** → select `Fill_porous_block` and `Drift_eliminator_porous_block` → increase **Refining Cells → Fluid Cells** (level `2` or `3`).
3. Right-click the project (`Dry_Air_1.5ms`) → **Run** → **Run**.
4. After solving, right-click the project → **Clone** twice and run at **Global Mesh Level `5`** and **Level `6`**.
5. Accept the mesh when $\Delta P_{\text{fill}}$ changes by **less than ~3 %** between the last two mesh levels and all Goal convergence plots have flattened out.

---

### Step 9: Run All Four Velocities & Verify Setup
Clone the mesh-independent project for face velocities `1.0`, `1.5`, `2.0`, and `2.5 m/s` and compare against the hand-calculation targets from `Project_Explanation_and_SolidWorks_Simulation.md`:

| Face velocity (m/s) | Expected air mass flow (kg/s) | Expected mean stack velocity (m/s) | Expected $\Delta P_{\text{fill}}$ (Pa) |
|---|---|---|---|
| `1.0` | `0.276` | `2.49` | `~1.4` |
| `1.5` | `0.414` | `3.74` | `~3.1` |
| `2.0` | `0.552` | `4.99` | `~5.5` |
| `2.5` | `0.690` | `6.24` | `~8.6` |

> Matching this table confirms your SolidWorks porous resistance inputs were applied correctly. It is **not** experimental validation of jute stick fill until you measure $\Delta P$ across the real fill with a micromanometer and refit $A_X$.

---

### Step 10: Generate Report Plots
Under **Results** in the Flow Simulation tree:
1. **Cut Plot (Velocity):** Insert on the `Y = 0` mid-plane with **Contours + Vectors** (shows flow distribution and plenum turning).
2. **Cut Plot (Static Pressure):** Insert on `Y = 0` (shows pressure drop across fill and drift eliminator).
3. **Surface Plot (Fill Face Velocity):** Insert on the fill inlet face (`X = 100 mm`) to verify airflow uniformity.
4. **Flow Trajectories:** Insert from the **Inlet Lid inner face** (`40–60` trajectories colored by Velocity) to identify dead zones in the plenum.

---

## 4. Study 2 (Optional): Droplet Carryover (Particle Study)

After Study 1 converges:
1. Right-click **Particle Studies → Insert** in the Flow Simulation tree.
2. Select **`Water (liquid)`** as the particle material.
3. Define injection across the top of `Fill_porous_block` (`Z = 1220 mm`, `X = 100–400 mm`, `Y = -200..200 mm`).
4. Set droplet diameter = **`3 mm`**, mass flow rate = **`0.25 kg/s`** (`15 L/min`) or `0.333 kg/s` (`20 L/min`), initial velocity = **`-0.2 m/s` in Z**.
5. Run and inspect whether `1.0–2.5 m/s` cross-flow air carries droplets into `Drift_eliminator_porous_block`. Report this as **indicative only** (film cooling and evaporation are not modeled).

---

## 5. Study 3 (Optional): Frame Structural Check

1. Open **`Cooling_Tower_Test_Rig (1).SLDASM`**.
2. Enable **Tools → Add-Ins → SOLIDWORKS Simulation** and start a **New Study → Static**.
3. Exclude/suppress all parts except **`Frame`** and **`Supports_and_panel_post`**, and apply **Plain Carbon Steel** (or Mild Steel).
4. Fix the bottom faces of the frame feet (`Z = 0`) using **Fixed Geometry**.
5. Apply **Gravity** (`9.81 m/s²` downward) plus distributed **Force** loads for the cold basin water (~`30 kg` = `294 N`), hot water tank (~`38 kg` = `373 N`, if mounted on frame/check separately), and fan/motor weight.
6. Mesh and **Run**, then verify **Factor of Safety (FOS) > 3** and acceptable deflection.

---

## 6. CAD Checklist Before Final Figures
Per [`docs/design_methodology.md`](../../../docs/design_methodology.md), remember to add the **differential pressure gauge (`PDI`)**, **anemometer (`AI`)**, and **fan power meter (`JI`)** shown in [`Fig2_PID_Schematic.png`](../../../images/project_images/Fig2_PID_Schematic.png) to `Cooling_Tower_Test_Rig (1).SLDASM`.
