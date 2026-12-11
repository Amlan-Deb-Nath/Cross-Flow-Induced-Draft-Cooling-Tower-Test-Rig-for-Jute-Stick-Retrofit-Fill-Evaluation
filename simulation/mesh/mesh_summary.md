# Mesh Summary & Convergence Notes

## 1. Executed Mesh Configurations (Extracted from `1.xmlconfig`, `1.info.json`, and `1.cpt.stdout`)

| Parameter | Run 1 (`Dry_air`) | Run 2 (`Dry_air_simulation_1`) |
|---|---|---|
| **Base Grid (`Nx × Ny × Nz`)** | `10 × 6 × 12` (`Result resolution = 4`) | `38 × 18 × 44` (`Result resolution = 6`) |
| **Cells per Gap** | `7` | `14` |
| **Thin Channel Refinement** | Enabled (`Max level = 2`) | Enabled (`Max level = 1` global, `2` local) |
| **Local Mesh (`Local Mesh 1`)** | `FluidCellsRefinementLevel = 3` on porous blocks | `FluidCellsRefinementLevel = 3` on `Fill_porous_block` |
| **Mesher Bricks** | `82,704` | `2,209,217` |
| **Total Fluid Cells** | `87,048` | `2,120,046` |
| **Solid Cells** | `8,860` | `174,578` |
| **Partial Fluid/Solid Cells** | `13,204` | `85,174` |
| **CVs in Porous Region** | `69,360` | `2,008,360` |
| **Mesher CPU Time / Peak RAM** | `< 1 s` / `~149 MB` | `9 s` / `~2.38 GB` (mesher), `~10.3 GB` (solver) |

---

## 2. Mesh-Independence Status
- **Status:** **Not yet completed.** Unsolved cloned project folders (`2/`, `3/`, `New/2/`) exist in the local workspace, but only one mesh level per geometry was executed.
- **Recommended Next Step:** With `Fill_porous_block` set to `Porosity = 0.914` and `A_X = 4.6 kg/m⁴`, run three mesh levels (e.g., Global Resolution `4`, `5`, and `6` with Local Mesh Level `2–3` on louvres/drift blades) and verify that `Equation Goal 1` ($\Delta P_{\text{fill}}$) varies by `< 3%` between the finest two meshes.
