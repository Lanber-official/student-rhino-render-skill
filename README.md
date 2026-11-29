# Rhino Spatial Render (`rhino-spatial-render`)

A Path A Agent Skill built and tested in **Google Antigravity** for rendering calibrated Rhino 8.5 (`.3dm`) spatial design views (`Perspective`, `AXO`, `Plan`, `Section`) using Rhino's built-in **Cycles** engine (`RhinoRenderCycles.rhp`) while locking structural geometry, camera parameters, and grounded human figures.

## Purpose

- **What it does**: Reads a `.3dm` model via a non-destructive temporary copy, validates `01_Locked::*` layers and `NamedViews`, applies approved `02_Variable::*` material or Sun/Skylight/resolution overrides, executes real Rhino 8.5 Cycles rendering, and verifies output PNG integrity and spatial/figure constraints.
- **Not applicable for**: Modeling from scratch, modifying locked geometry or cameras, structural/daylight simulation, text-to-image generation without a `.3dm` file (Path B), or non-rendering text tasks.

## Requirements

- **Agent Runtime**: Google Antigravity (or Agent Skills-compatible environment supporting `.agents/skills/<skill-name>/SKILL.md`).
- **3D & Render Engine**: Rhinoceros 8 Commercial (`8.5.24072.13001`, `C:\Program Files\Rhino 8\System\Rhino.exe`), `RhinoCode.exe`, and built-in `RhinoRenderCycles.rhp` (tested on `NVIDIA GeForce RTX 4060 Laptop GPU (Cuda)`).
- **Python Environment**: `D:\anaconda\python.exe` (Python 3.13.9) with `rhino3dm` (`8.35.0`) and `Pillow` (`12.3.0`).
- **Credentials**: No external paid API keys required; uses local licensed Rhino 8.5 installation.

## Skill Location

- Skill definition: `.agents/skills/rhino-spatial-render/SKILL.md`
- Layer & view reference: `.agents/skills/rhino-spatial-render/references/model-layers-and-views.md`
- Render & verification script: `.agents/skills/rhino-spatial-render/scripts/render_rhino_view.py`

## Inputs and Outputs

- **Sample Input Model**: `examples/input/waterfront-pavilion.3dm` (non-confidential landscape waterfront pavilion test model created for reproducible course demonstration; 17 layers, 4 `NamedViews`, 3 grounded human figures `H1–H3`).
- **Outputs** (non-overwriting PNGs in `examples/output/`):
  - `trial-01.png` — Phase 1 baseline `Perspective_Main` Cycles render
  - `run-01.png` / `run-01-v2.png` — T1 `Perspective_Main` with `02_Variable::Pavilion_Canopy_Louvers` set to matte `terracotta`
  - `run-02-v2.png` — T2 `Section_AA` orthographic section render (`ClippingPlane` at `X=0.0`)
  - `run-03-v2.png` — T2b `AXO_Iso` parallel isometric render

## How to Run

1. Open this repository in **Google Antigravity** on a Windows machine with Rhino 8.5 installed.
2. Verify `Rhino.exe`, `RhinoCode.exe`, and `D:\anaconda\python.exe` (`rhino3dm`, `pillow`) are available.
3. Invoke `/rhino-spatial-render` (or run the script directly for verification):
   ```powershell
   D:\anaconda\python.exe .agents/skills/rhino-spatial-render/scripts/render_rhino_view.py `
     --model examples/input/waterfront-pavilion.3dm `
     --view Perspective_Main `
     --louvers-material terracotta `
     --resolution 1280x800 `
     --samples 96 `
     --output examples/output/run-custom.png
   ```
4. Inspect the generated PNG in `examples/output/` and confirm source `.3dm` SHA256 remains unchanged.

## Testing

See [tests/test-log.md](tests/test-log.md) for complete **T1 (Normal)**, **T2 (Valid View Variations: `Section_AA`, `AXO_Iso`)**, **T3 (Missing/Locked/Empty Layer Boundary Checks)**, and **Revision History**.

## Limitations and Sources

- Requires a local Windows Rhino 8.5 installation (`Rhino.exe` + `RhinoCode.exe`); cannot render inside headless Linux containers without Rhino.
- In `examples/input/waterfront-pavilion.3dm`, `02_Variable::Context_Props` currently contains 0 objects, so targeting it is intentionally rejected by pre-flight validation.
- Follows the [Agent Skills Specification](https://agentskills.io/specification) and course guidelines for `FINAL / 2026`.
