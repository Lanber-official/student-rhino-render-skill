# Model Layers, NamedViews & Spatial Anchors Reference

Reference baseline for `examples/input/waterfront-pavilion.3dm` (Rhino 8 Commercial, `UnitSystem.Meters`, 144 valid geometries).

## Layer Structure (17 Layers)

### Locked Layers (`01_Locked::*` — 9 Sub-layers, Never Modify)
- `01_Locked::Site_Water`
- `01_Locked::Site_Ground`
- `01_Locked::Waterfront_Guardrail`
- `01_Locked::Deck_D1_And_Steps`
- `01_Locked::Entrance_E1` (includes `E1_Walkway_Axis` and `E1_Threshold_Step`)
- `01_Locked::Pavilion_P1_Structure`
- `01_Locked::Bench_B1`
- `01_Locked::Planters_And_Trees` (3 planted trees)
- `01_Locked::Human_Figures` (grounded figures `H1`, `H2`, `H3`)

### Variable Layers (`02_Variable::*` — Allowed Material Overrides)
- `02_Variable::Pavilion_Canopy_Louvers` (17 Breps — e.g. cedar timber, dark bronze, matte terracotta, anodized aluminum)
- `02_Variable::Promenade_Paving_Accent` (2 Breps — e.g. slate stone, light granite, warm sandstone)
- `02_Variable::Context_Props` (0 objects in baseline `.3dm` — do not target unless geometry exists in the active `.3dm`)

### Tool Layer (`99_Tools::*`)
- `99_Tools::Section_Clip_AA` (hidden reference surface at `X=0.0`, used to position temporary native `ClippingPlane` only when rendering `Section_AA`)

## Calibrated `NamedViews` (16:10 Aspect Ratio)
1. `Perspective_Main` — 30 mm eye-level perspective showing pavilion `P1`, deck `D1`, entrance `E1`, trees, water reflection, and `H1–H3`.
2. `AXO_Iso` — Parallel isometric axonometric view.
3. `Plan_Top` — Top orthographic plan view.
4. `Section_AA` — Parallel section view along `X=0.0` looking East (`+X` / `-X` per saved view).

## Grounded Human Figures & Cross-View Anchors
- `H1` (Standing, `1.71 m`): On `E1_Walkway_Axis` (`Z_min = 0.000 m`), `0.159 m` clear of `E1_Threshold_Step`.
- `H2` (Seated, vertical span `1.29 m`, `Z = [0.150, 1.442]`): Seated on `Bench_B1` facing water.
- `H3` (Walking, `1.69 m`): On `D1_Step_2` (`Z_min = -0.150 m`).
- **Cross-view anchors**: `Entrance_E1`, `Deck_D1_And_Steps`, `Pavilion_P1_Structure`, `Bench_B1`, and the 3 trees in `01_Locked::Planters_And_Trees`.
