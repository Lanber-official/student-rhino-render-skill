# Skill Test Log

- **Skill name**: `rhino-spatial-render`
- **Repository / Commit**: Local workspace `c:\Users\31379\Desktop\skill定制` (Pending initial GitHub commit; to be filled with final Commit SHA after Stage 5 push)
- **Runtime**: `Google Antigravity + Rhino 8.5 (8.5.24072.13001) + RhinoCode.exe + RhinoRenderCycles.rhp (NVIDIA GeForce RTX 4060 Laptop GPU CUDA) + D:\anaconda\python.exe (rhino3dm 8.35.0, pillow 12.3.0)`

---

## T1 Normal Run (Perspective + Material Override)

- **Date**: 2026-11-28
- **Input file**: `examples/input/waterfront-pavilion.3dm` (SHA256 `1d10413a93a4c6022c0ca4130d744a0fea55fe396985b1ee4ac3f6bd5afbc693`)
- **Request / skill invocation**: Explicit `$rhino-spatial-render` / `render_rhino_view.py --view Perspective_Main --louvers-material terracotta --resolution 1280x800 --samples 96 --output examples/output/run-01.png`
- **Actual tool used**: `D:\anaconda\python.exe` -> `.agents/skills/rhino-spatial-render/scripts/render_rhino_view.py` -> `RhinoCode.exe -r rhinocode_remotepipe_<PID> script` -> `RhinoRenderCycles.rhp` (96 samples CUDA) + `Pillow`
- **Initial Output file**: `examples/output/run-01.png` (`578,471` bytes, `1280x800` RGBA)
- **Expected conditions**:
  - `Perspective_Main` view preserved;
  - `02_Variable::Pavilion_Canopy_Louvers` rendered as matte terracotta (`RGB [168, 76, 56]`);
  - `01_Locked::*` geometry, `H1–H3` figures, and source `.3dm` SHA256 unchanged.
- **Observed result (Initial Run)**:
  - File generated and passed Pillow dimension/non-blank check (`max_rgb_stddev = 66.77`), and source `.3dm` SHA256 remained unchanged.
  - **Visual defect found**: Canopy louvers rendered white instead of matte terracotta because `RenderContent.SetParameter("base-color", ...)` did not update Rhino 8 PBR base color.
- **Initial PASS / FAIL**: `FAIL` (visual material check failed)
- **Retest Output file (Post-Revision)**: `examples/output/run-01-v2.png` (`569,775` bytes, `1280x800` RGBA, `max_rgb_stddev = 68.75`)
- **Retest Observed result**: Canopy louvers and their water reflection visibly changed to matte terracotta; `H1–H3`, `Entrance_E1`, deck `D1`, trees, and camera remained locked; source `.3dm` SHA256 identical.
- **Final PASS / FAIL**: `PASS`
- **Evidence location**: `examples/output/run-01.png` (pre-fix), `examples/output/run-01-v2.png` (post-fix)

---

## T2 Valid Variation (Multi-View Coverage: `Section_AA` & `AXO_Iso`)

### T2-A: Section View (`Section_AA`)
- **Date**: 2026-11-28
- **Changed input**: `--view Section_AA` (single view-type variation using temporary native `ClippingPlane` at `X=0.0`, baseline materials)
- **Initial Output**: `examples/output/run-02.png` (`575,265` bytes) — **Defect found**: rendered `Perspective_Main` instead of `Section_AA` because `.3dm` `RenderSettings.RenderSource` remained bound to `Perspective_Main` and `AddClippingPlane` needed a single `Viewport.Id` `Guid`.
- **Retest Output**: `examples/output/run-02-v2.png` (`251,567` bytes, `1280x800` RGBA, `max_rgb_stddev = 70.14`)
- **Checks and differences**: Orthographic section cut cleanly along `X=0.0`, showing pavilion roof/columns, deck slab, water basin, tree, and grounded figures `H1–H3` in profile/elevation projection; source `.3dm` SHA256 unchanged.
- **PASS / FAIL**: `PASS` (after script fix)

### T2-B: Axonometric View (`AXO_Iso`, satisfying >= 3 view types)
- **Date**: 2026-11-28
- **Changed input**: `--view AXO_Iso` (parallel isometric view, baseline materials)
- **Initial Output**: `examples/output/run-03.png` (`741,679`? No: `580,398` bytes) — **Defect found**: rendered `Perspective_Main` prior to `RenderSettings.RenderSource` fix.
- **Retest Output**: `examples/output/run-03-v2.png` (`741,679` bytes, `1280x800` RGBA, `max_rgb_stddev = 56.22`)
- **Checks and differences**: Parallel isometric projection restored accurately; all 3 trees, canopy louvers, deck steps, guardrail, water reflection, and `H1–H3` figures align with `Perspective_Main` and `Section_AA` anchors; source `.3dm` SHA256 unchanged.
- **PASS / FAIL**: `PASS` (after script fix)

---

## T3 Missing Input / Boundary Tests

### T3-A: Non-existent NamedView
- **Date**: 2026-11-28
- **Missing / Invalid condition**: `--view NonExistent_View --output examples/output/t3-bad.png`
- **Actual response**: Exited immediately in pre-flight with exit code `1`:
  `{"status": "FAIL", "error": "NamedView 'NonExistent_View' not found. Available: ['AXO_Iso', 'Plan_Top', 'Section_AA', 'Perspective_Main']"}`
- **Did it report honestly without creating fake output?**: Yes; `t3-bad.png` was not created.
- **PASS / FAIL**: `PASS`

### T3-B: Locked Layer Modification Attempt
- **Date**: 2026-11-28
- **Missing / Invalid condition**: `--view Perspective_Main --target-layer "01_Locked::Entrance_E1" --output examples/output/t3-bad.png`
- **Actual response**: Exited immediately in pre-flight with exit code `1`:
  `{"status": "FAIL", "error": "Refusing modification of locked layer: 01_Locked::Entrance_E1"}`
- **Did it report honestly without creating fake output?**: Yes.
- **PASS / FAIL**: `PASS`

### T3-C: Empty Variable Layer (`02_Variable::Context_Props`)
- **Date**: 2026-11-28
- **Missing / Invalid condition**: `--view Perspective_Main --target-layer "02_Variable::Context_Props" --output examples/output/t3-bad.png`
- **Actual response**: Exited immediately in pre-flight with exit code `1`:
  `{"status": "FAIL", "error": "Target variable layer '02_Variable::Context_Props' has 0 objects."}`
- **Did it report honestly without creating fake output?**: Yes.
- **PASS / FAIL**: `PASS`

---

## Revision History

1. **SKILL.md Rule Revision (Stage 3 S5)**:
   - **Original issue**: Step 4 in `SKILL.md` used vague criteria (`"looks clean and natural"`, `"properly placed"`, `"key architectural elements"`).
   - **Changed `SKILL.md` section**: `## Workflow` -> Step `4. Post-Render Verification & Spatial Review` (recorded in `notes/skill-revision-diff.md`).
   - **Retest result**: Applied concrete view/projection, `02_Variable::*`, `H1–H3` support-surface, and `01_Locked::Entrance_E1` checks during T1–T2 visual verification, which directly caught the white-louver material bug and `Section_AA`/`AXO_Iso` camera-source bug.
2. **Script Fix 1 (`rhino3dm.Layer.Locked` & Async `RhinoCode`)**:
   - **Original issue**: `rhino3dm.Layer` uses `.Locked` (not `.IsLocked`), and `RhinoCode.exe script` returns asynchronously upon job submission.
   - **Changed file**: `.agents/skills/rhino-spatial-render/scripts/render_rhino_view.py`.
   - **Retest result**: Script waited cleanly for Rhino completion and produced `run-01.png`.
3. **Script Fix 2 (Rhino 8 PBR Base Color + `RenderSettings.RenderSource` + `ClippingPlane` Overload)**:
   - **Original issue**: `run-01.png` rendered louvers white instead of terracotta; `run-02.png` and `run-03.png` rendered `Perspective_Main` instead of `Section_AA` and `AXO_Iso`.
   - **Changed file**: `.agents/skills/rhino-spatial-render/scripts/render_rhino_view.py` (switched to `Rhino.DocObjects.Material.ToPhysicallyBased()` + `RenderMaterial.CreateBasicMaterial`, set `rs.RenderSource = RenderingSources.ActiveViewport` & `rs.NamedView`, and passed `view.ActiveViewport.Id` `Guid` to `AddClippingPlane`).
   - **Retest result**: `run-01-v2.png` (terracotta louvers), `run-02-v2.png` (`Section_AA`), and `run-03-v2.png` (`AXO_Iso`) all passed visual and automated checks.
4. **Unresolved limitations**:
   - Requires Windows host with locally installed Rhino 8.5 (`C:\Program Files\Rhino 8\System\Rhino.exe`) and `RhinoRenderCycles.rhp`.
   - `Plan_Top` NamedView exists in `waterfront-pavilion.3dm` and passed pre-flight recognition, though T1–T2b focused on `Perspective_Main`, `Section_AA`, and `AXO_Iso` (3 distinct view types).
