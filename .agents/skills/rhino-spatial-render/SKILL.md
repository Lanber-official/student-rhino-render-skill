---
name: rhino-spatial-render
description: Render Rhino 8.5 (.3dm) spatial design models from calibrated NamedViews (Perspective, AXO, Plan, Section) using Rhino's built-in Cycles renderer while locking structural geometry, camera parameters, and grounded human figures. Use when the user provides a readable .3dm file, target NamedView(s), and allowed material, sun/skylight, or resolution settings. Do not use for 3D modeling from scratch, modifying locked layers or cameras, structural/daylight simulation, text-to-image generation without a .3dm model, or non-rendering text tasks.
---

# Rhino Spatial Render

Render architectural and landscape Rhino 8.5 (`.3dm`) models into non-overwriting PNG images via Rhino's built-in Cycles engine (`RhinoRenderCycles.rhp`), while preserving source model integrity, locked layers, camera projections, and grounded human figures.

## Preconditions

1. Confirm a readable `.3dm` file path is provided (course baseline: `examples/input/waterfront-pavilion.3dm`).
2. Confirm one or more valid `NamedViews` exist in the `.3dm` (for full course deliverables, cover at least 3 distinct view types among `Perspective_Main`, `AXO_Iso`, `Plan_Top`, and `Section_AA`).
3. Confirm requested changes target only allowed variables (`02_Variable::*` materials, Rhino Sun/Skylight, 16:10 resolution, Cycles samples, or non-overwriting output path).
4. Confirm local Rhino 8.5 (`C:\Program Files\Rhino 8\System\Rhino.exe`) and `RhinoCode.exe` / `RhinoRenderCycles.rhp` are available; if unavailable, stop and report the missing dependency instead of fabricating output.

## Required Inputs

- **Required**:
  - Path to a readable `.3dm` model (processed via temporary copy/memory; source `.3dm` is never modified).
  - Target `NamedView` name(s) present in the `.3dm`.
  - Target `02_Variable::*` material overrides and/or Sun/Skylight settings (or explicit confirmation to use baseline settings).
- **Optional**:
  - 16:10 output resolution (default: `1280x800`; supported: `960x600`, `1920x1200`).
  - Cycles sample count (default: `96`).
  - Output PNG path (default: `examples/output/run-XX.png`; must not already exist).

## Reference Files

- Read [model-layers-and-views.md](references/model-layers-and-views.md) when mapping `01_Locked::*`, `02_Variable::*`, `99_Tools::Section_Clip_AA`, `NamedViews`, or human figures `H1–H3`.
- Execute rendering and automated pre/post checks using [render_rhino_view.py](scripts/render_rhino_view.py) with `D:\anaconda\python.exe`.

## Workflow

1. **Pre-flight Read-Only Inspection**
   - Record the source `.3dm` SHA256 hash and file size.
   - Inspect layers and `NamedViews` using `rhino3dm` (without opening for write).
   - Verify every requested `NamedView` exists; verify any requested material-override layer is under `02_Variable::*` and contains `> 0` geometry objects.
   - Verify the target output PNG path does not already exist (never overwrite `trial-01.png` or prior `run-*.png` outputs).
2. **Lock & Scope Check**
   - Reject requests that modify `01_Locked::*` geometry/materials, alter `NamedViews` camera parameters, create/delete 3D geometry, or request non-rendering text tasks.
3. **Real Cycles Render Execution**
   - Copy the `.3dm` to a temporary working path so the source `.3dm` remains byte-identical.
   - Connect to Rhino 8.5 via `RhinoCode.exe -r rhinocode_remotepipe_<PID>` (launching `Rhino.exe /nosplash` if not already running).
   - Restore the target `NamedView`; if rendering `Section_AA` (or a `Section_*` view), temporarily enable a native `ClippingPlane` aligned with `99_Tools::Section_Clip_AA`.
   - Apply only the approved `02_Variable::*` material overrides and Sun/Skylight/resolution/sample settings.
   - Set current renderer to `RhinoRenderCycles`, run `_-Render`, save to the target PNG via `_-SaveRenderWindowAs`, and close the render window without saving the temporary `.3dm`.
4. **Post-Render Verification & Spatial Review**
   - Verify the output PNG exists, `size > 0`, opens cleanly in Pillow (`PIL.Image`), matches the requested pixel dimensions, and is not a blank single-color frame.
   - Verify source `.3dm` SHA256 is unchanged.
   - Visually inspect the rendered PNG against the requested view type (`Perspective_Main`, `AXO_Iso`, `Plan_Top`, or `Section_AA` at `X=0.0`): confirm projection matches the `NamedView`, target `02_Variable::*` materials (`Pavilion_Canopy_Louvers` / `Promenade_Paving_Accent`) or Sun angle show visible change compared with `trial-01.png`, grounded figures `H1–H3` remain on their support surfaces (`E1_Walkway_Axis`, `Bench_B1`, `D1_Step_2`) with matching projection, and `01_Locked::Entrance_E1` plus primary circulation remain unobstructed.
5. **Structured Report**
   - Report `Runtime` (`Google Antigravity + Rhino 8.5.24072.13001 + RhinoRenderCycles.rhp`), exact command/script invoked, input `.3dm` & SHA256, `NamedView`, applied parameters, output PNG path/dimensions/size, and `PASS/FAIL` for each check.

## Missing Input / Failure Handling

- Missing or unreadable `.3dm`, missing `NamedView`, or missing material/view target: stop immediately and report the exact missing item.
- Request touches `01_Locked::*`, camera modification, geometry creation, or empty variable layer (e.g. `02_Variable::Context_Props` with 0 objects): stop and explain why the request is out of scope or invalid.
- Rhino 8.5 / `RhinoCode` / `RhinoRenderCycles.rhp` unavailable or render fails: report the exact failure stage and error output; never generate placeholder images or claim completion.
- Output PNG missing, zero-byte, unreadable, or blank: mark status as `FAIL / Incomplete`.

## Completion

Report `Completed` only when the output PNG exists on disk, passes Pillow integrity and non-blank checks, preserves source `.3dm` SHA256, and passes view/material/figure inspection.
