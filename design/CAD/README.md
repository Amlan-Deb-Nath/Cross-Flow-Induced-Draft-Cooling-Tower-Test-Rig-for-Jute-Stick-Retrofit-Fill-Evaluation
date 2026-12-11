# CAD Files & Geometry Overview

All CAD assemblies preserve the coordinate convention defined in [`cooling_tower_model.py`](cooling_tower_model.py):
- **`+X`:** Horizontal airflow direction (`0` to `900 mm` rig length; `0` to `1490 mm` including hot water tank)
- **`Y`:** Rig width (`-220` to `+220 mm` casing; `-200` to `+200 mm` fill)
- **`+Z`:** Vertical upward (`0` to `1610 mm` overall height)

---

## Directory Contents

| Folder / File | Purpose | Key Contents |
|---|---|---|
| [`cooling_tower_model.py`](cooling_tower_model.py) | Parametric CadQuery generator | Builds all 36 mechanical parts, computes fill surface area (`2.48 m²`) and void fraction (`0.914`) |
| [`full_rig/`](full_rig/) | Complete 3D mechanical assembly | `Cooling_Tower_Test_Rig (1).SLDASM` + `Cooling_Tower_Test_Rig (1).step` (`36` parts) |
| [`flowsim_simplified_porosity_only/`](flowsim_simplified_porosity_only/) | Simplified CFD assembly (Run 1) | `SolidWorks_FlowSim_Simplified.SLDASM/.step` (`Casing_shell`, `Fill_porous_block`, `Drift_eliminator_porous_block`) + `LID1`–`LID6.SLDPRT` |
| [`flowsim_detailed_internal/`](flowsim_detailed_internal/) | Detailed internal CFD assembly (Run 2) | Upgraded `SolidWorks_FlowSim_Simplified.SLDASM` with explicit `INLET LOUVERS.SLDPRT`, `Drift_eliminator.SLDPRT`, `FAN.SLDPRT`, `LID1–2.SLDPRT`, `ring.SLDPRT`, plus `Flow_Test_Rig.SLDASM` |
| [`fluent_air_domain/`](fluent_air_domain/) | Ansys Fluent air-domain geometry | `Fluent_Air_Domain.SLDASM` + `.step` (`6` air zones: `inlet`, `fill`, `gap`, `drift`, `plenum`, `stack`) |

---

## SolidWorks Section View

![SolidWorks Section View of Full CAD Rig](../../images/CAD_visualizations/cad_section_solidworks.png)

*Figure: SolidWorks section view of `Cooling_Tower_Test_Rig (1).SLDASM` showing crossed jute sticks, chevron drift eliminator, transparent acrylic side panel, cold water basin, and recirculation piping.*

---

## Pending CAD Updates
- Add geometric representations for differential pressure gauge (`PDI`), anemometer (`AI`), and fan power meter (`JI`) to `Cooling_Tower_Test_Rig (1).SLDASM` before issuing final fabrication drawings.
- Add perimeter edge-seal gaskets and distribution basin leveling mounts.
