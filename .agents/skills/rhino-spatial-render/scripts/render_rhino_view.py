#!/usr/bin/env python3
"""Path A Rhino 8.5 Cycles renderer for the rhino-spatial-render Skill.

Performs read-only pre-flight checks via `rhino3dm`, renders a non-overwriting
PNG via Rhino 8.5 + `RhinoCode.exe` + `RhinoRenderCycles.rhp` on a temporary
copy of the `.3dm` file, and verifies output PNG integrity via `Pillow`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import rhino3dm
from PIL import Image, ImageStat

RHINO_EXE = Path(r"C:\Program Files\Rhino 8\System\Rhino.exe")
RHINOCODE_EXE = Path(r"C:\Program Files\Rhino 8\System\RhinoCode.exe")

ALLOWED_RESOLUTIONS = {
    "960x600": (960, 600),
    "1280x800": (1280, 800),
    "1920x1200": (1920, 1200),
}

MATERIAL_PRESETS = {
    "cedar": {"rgb": [186, 132, 84], "roughness": 0.55, "metallic": 0.0, "name": "Preset_Cedar"},
    "terracotta": {"rgb": [168, 76, 56], "roughness": 0.78, "metallic": 0.0, "name": "Preset_Matte_Terracotta"},
    "dark-bronze": {"rgb": [58, 52, 46], "roughness": 0.35, "metallic": 0.85, "name": "Preset_Dark_Bronze"},
    "light-oak": {"rgb": [210, 174, 126], "roughness": 0.48, "metallic": 0.0, "name": "Preset_Light_Oak"},
    "slate-stone": {"rgb": [88, 94, 100], "roughness": 0.70, "metallic": 0.0, "name": "Preset_Slate_Stone"},
    "warm-sandstone": {"rgb": [198, 178, 146], "roughness": 0.72, "metallic": 0.0, "name": "Preset_Warm_Sandstone"},
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def find_rhinocode_pipes() -> list[str]:
    try:
        pipes = [p for p in os.listdir(r"\\.\pipe") if p.startswith("rhinocode_remotepipe_")]
        return sorted(pipes)
    except OSError:
        return []


def ensure_rhino_pipe(timeout_sec: int = 60) -> str:
    pipes = find_rhinocode_pipes()
    if pipes:
        return pipes[0]
    if not RHINO_EXE.exists():
        raise RuntimeError(f"Rhino executable not found at {RHINO_EXE}")
    subprocess.Popen([str(RHINO_EXE), "/nosplash"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        pipes = find_rhinocode_pipes()
        if pipes:
            time.sleep(3)
            return pipes[0]
        time.sleep(1.5)
    raise RuntimeError("Timed out waiting for Rhino 8 rhinocode_remotepipe_<PID>.")


def preflight_check(
    model_path: Path,
    view_name: str,
    output_path: Path,
    louver_preset: str | None,
    paving_preset: str | None,
    custom_layer: str | None,
) -> dict:
    if not model_path.exists() or not model_path.is_file():
        raise FileNotFoundError(f"Input .3dm not found: {model_path}")
    if output_path.exists():
        raise FileExistsError(f"Refusing to overwrite existing output file: {output_path}")

    model = rhino3dm.File3dm.Read(str(model_path))
    if model is None:
        raise RuntimeError(f"Failed to read .3dm model: {model_path}")

    named_views = [v.Name for v in model.NamedViews]
    if view_name not in named_views:
        raise ValueError(f"NamedView '{view_name}' not found. Available: {named_views}")

    layers_by_full = {layer.FullPath: layer for layer in model.Layers}
    locked_layers = [lp for lp, lyr in layers_by_full.items() if lp.startswith("01_Locked::")]
    unlocked_locked = [lp for lp in locked_layers if not layers_by_full[lp].Locked]
    if unlocked_locked:
        raise RuntimeError(f"Locked layer invariant violated; unlocked: {unlocked_locked}")

    if custom_layer:
        if custom_layer.startswith("01_Locked"):
            raise PermissionError(f"Refusing modification of locked layer: {custom_layer}")
        if custom_layer not in layers_by_full:
            raise ValueError(f"Target layer not found: {custom_layer}")

    layer_obj_counts: dict[str, int] = {}
    for obj in model.Objects:
        idx = obj.Attributes.LayerIndex
        if 0 <= idx < len(model.Layers):
            lp = model.Layers[idx].FullPath
            layer_obj_counts[lp] = layer_obj_counts.get(lp, 0) + 1

    if louver_preset and layer_obj_counts.get("02_Variable::Pavilion_Canopy_Louvers", 0) == 0:
        raise RuntimeError("Variable layer 02_Variable::Pavilion_Canopy_Louvers has 0 objects.")
    if paving_preset and layer_obj_counts.get("02_Variable::Promenade_Paving_Accent", 0) == 0:
        raise RuntimeError("Variable layer 02_Variable::Promenade_Paving_Accent has 0 objects.")
    if custom_layer and layer_obj_counts.get(custom_layer, 0) == 0:
        raise RuntimeError(f"Target variable layer '{custom_layer}' has 0 objects.")

    return {
        "source_sha256": sha256_file(model_path),
        "named_views": named_views,
        "locked_count": len(locked_layers),
        "object_count": len(model.Objects),
    }


def build_rhino_inner_script(cfg_path: Path) -> str:
    return f'''#! python 3
import json
import os
import traceback
import System
import Rhino
import Rhino.Render as rr
import Rhino.Geometry as rg
import scriptcontext as sc

with open(r"{cfg_path}", "r", encoding="utf-8") as f:
    cfg = json.load(f)

status = {{"ok": False, "step": "init"}}
def save_status():
    with open(cfg["status_json"], "w", encoding="utf-8") as sf:
        json.dump(status, sf, ensure_ascii=False, indent=2)

doc = None
try:
    status["step"] = "open_doc"
    save_status()
    if Rhino.RhinoDoc.ActiveDoc is not None:
        Rhino.RhinoDoc.ActiveDoc.Modified = False
    ok_open = Rhino.RhinoApp.RunScript(f'_-Open "{{cfg["temp_model"]}}"', False)
    doc = Rhino.RhinoDoc.ActiveDoc
    if not ok_open or doc is None:
        raise RuntimeError(f"Failed to open temporary .3dm via _-Open (ok_open={{ok_open}}).")
    sc.doc = doc

    status["step"] = "materials"
    save_status()
    for layer_path, mat_spec in cfg["material_overrides"].items():
        idx = doc.Layers.FindByFullPath(layer_path, -1)
        if idx < 0:
            raise RuntimeError("Layer not found: " + layer_path)
        mat = Rhino.DocObjects.Material()
        mat.Name = mat_spec["name"]
        r_i, g_i, b_i = [int(c) for c in mat_spec["rgb"]]
        mat.DiffuseColor = System.Drawing.Color.FromArgb(r_i, g_i, b_i)
        mat.ToPhysicallyBased()
        pbr = mat.PhysicallyBased
        pbr.BaseColor = Rhino.Display.Color4f(r_i / 255.0, g_i / 255.0, b_i / 255.0, 1.0)
        pbr.Roughness = float(mat_spec["roughness"])
        pbr.Metallic = float(mat_spec["metallic"])
        rc = rr.RenderMaterial.CreateBasicMaterial(mat, doc)
        layer = doc.Layers[idx]
        layer.RenderMaterial = rc
        layer.CommitChanges()

    status["step"] = "sun"
    if cfg.get("sun_altitude") is not None or cfg.get("sun_azimuth") is not None:
        sun = doc.Lights.Sun
        sun.Enabled = True
        if cfg.get("sun_altitude") is not None and cfg.get("sun_azimuth") is not None:
            sun.SetPosition(float(cfg["sun_altitude"]), float(cfg["sun_azimuth"]))
        doc.Lights.Sun.SkylightOn = True

    status["step"] = "named_view"
    save_status()
    nv_idx = doc.NamedViews.FindByName(cfg["view_name"])
    if nv_idx < 0:
        raise RuntimeError("NamedView not found: " + cfg["view_name"])
    view = doc.Views.ActiveView
    doc.NamedViews.Restore(nv_idx, view.ActiveViewport)
    view.Redraw()

    status["step"] = "clipping"
    save_status()
    if cfg["view_name"].startswith("Section_"):
        plane = rg.Plane(rg.Point3d(0.0, 0.0, 0.0), rg.Vector3d(1.0, 0.0, 0.0))
        doc.Objects.AddClippingPlane(plane, 20.0, 20.0, view.ActiveViewport.Id)
        view.Redraw()

    status["step"] = "render_settings"
    save_status()
    rs = doc.RenderSettings
    rs.UseViewportSize = False
    rs.ImageSize = System.Drawing.Size(int(cfg["width"]), int(cfg["height"]))
    rs.RenderSource = Rhino.Render.RenderSettings.RenderingSources.ActiveViewport
    rs.NamedView = cfg["view_name"]
    doc.RenderSettings = rs

    Rhino.Render.Utilities.SetDefaultRenderPlugIn(System.Guid("fb921401-6f35-483e-8d1d-38d7e5516244"))
    Rhino.RhinoApp.RunScript(f'_-DocumentProperties _Render _Samples {{int(cfg["samples"])}} _Enter _Enter', False)

    status["step"] = "render"
    save_status()
    out_dir = os.path.dirname(cfg["output_png"])
    os.makedirs(out_dir, exist_ok=True)
    ok = Rhino.RhinoApp.RunScript('_-Render', False)
    if not ok:
        raise RuntimeError("Rhino _-Render command failed.")
    status["step"] = "save_png"
    save_status()
    ok_save = Rhino.RhinoApp.RunScript(f'_-SaveRenderWindowAs "{{cfg["output_png"]}}"', False)
    Rhino.RhinoApp.RunScript('_-CloseRenderWindow', False)
    if not ok_save or not os.path.exists(cfg["output_png"]):
        raise RuntimeError(f"Failed to save rendered PNG (ok_save={{ok_save}})")
    status["ok"] = True
except Exception as e:
    status["error"] = str(e)
    status["traceback"] = traceback.format_exc()
finally:
    if doc is not None:
        doc.Modified = False
    Rhino.RhinoApp.RunScript('_-New _None', False)
    with open(cfg["status_json"], "w", encoding="utf-8") as sf:
        json.dump(status, sf, ensure_ascii=False, indent=2)
'''


def verify_png(output_path: Path, expected_size: tuple[int, int]) -> dict:
    if not output_path.exists():
        raise FileNotFoundError(f"Output PNG missing: {output_path}")
    file_bytes = output_path.stat().st_size
    if file_bytes <= 0:
        raise RuntimeError(f"Output PNG is empty (0 bytes): {output_path}")
    with Image.open(output_path) as img:
        img.verify()
    with Image.open(output_path) as img:
        actual_size = img.size
        mode = img.mode
        stat = ImageStat.Stat(img.convert("RGB"))
        max_stddev = max(stat.stddev)
    if actual_size != expected_size:
        raise RuntimeError(f"PNG size mismatch: expected {expected_size}, got {actual_size}")
    if max_stddev < 1.0:
        raise RuntimeError(f"Output PNG appears blank/single-color (max stddev={max_stddev:.3f})")
    return {
        "bytes": file_bytes,
        "size": actual_size,
        "mode": mode,
        "max_rgb_stddev": round(max_stddev, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Render Rhino .3dm NamedView via Rhino 8.5 Cycles.")
    parser.add_argument("--model", required=True, help="Path to source .3dm file")
    parser.add_argument("--view", required=True, help="Target NamedView name")
    parser.add_argument("--output", required=True, help="Non-overwriting output PNG path")
    parser.add_argument("--resolution", default="1280x800", choices=sorted(ALLOWED_RESOLUTIONS))
    parser.add_argument("--samples", type=int, default=96)
    parser.add_argument("--louvers-material", choices=sorted(MATERIAL_PRESETS), default=None)
    parser.add_argument("--paving-material", choices=sorted(MATERIAL_PRESETS), default=None)
    parser.add_argument("--target-layer", default=None, help="Optional custom layer validation check")
    parser.add_argument("--sun-altitude", type=float, default=None)
    parser.add_argument("--sun-azimuth", type=float, default=None)
    args = parser.parse_args()

    model_path = Path(args.model).resolve()
    output_path = Path(args.output).resolve()
    width, height = ALLOWED_RESOLUTIONS[args.resolution]

    pre = preflight_check(
        model_path=model_path,
        view_name=args.view,
        output_path=output_path,
        louver_preset=args.louvers_material,
        paving_preset=args.paving_material,
        custom_layer=args.target_layer,
    )

    if not RHINOCODE_EXE.exists():
        raise RuntimeError(f"RhinoCode.exe not found at {RHINOCODE_EXE}")

    pipe = ensure_rhino_pipe()
    material_overrides = {}
    if args.louvers_material:
        material_overrides["02_Variable::Pavilion_Canopy_Louvers"] = MATERIAL_PRESETS[args.louvers_material]
    if args.paving_material:
        material_overrides["02_Variable::Promenade_Paving_Accent"] = MATERIAL_PRESETS[args.paving_material]

    with tempfile.TemporaryDirectory(prefix="rhino_render_", ignore_cleanup_errors=True) as tmp_dir:
        tmp = Path(tmp_dir)
        temp_model = tmp / model_path.name
        shutil.copy2(model_path, temp_model)

        status_json = tmp / "status.json"
        cfg_path = tmp / "render_cfg.json"
        cfg_path.write_text(
            json.dumps(
                {
                    "temp_model": str(temp_model),
                    "view_name": args.view,
                    "output_png": str(output_path),
                    "status_json": str(status_json),
                    "width": width,
                    "height": height,
                    "samples": args.samples,
                    "material_overrides": material_overrides,
                    "sun_altitude": args.sun_altitude,
                    "sun_azimuth": args.sun_azimuth,
                },
                indent=2,
            ),
            encoding="utf-8",
        )

        inner_py = tmp / "run_render.py"
        inner_py.write_text(build_rhino_inner_script(cfg_path), encoding="utf-8")

        proc = subprocess.run(
            [str(RHINOCODE_EXE), "-v", "-r", pipe, "script", str(inner_py)],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"RhinoCode submission failed (exit {proc.returncode}):\n{proc.stdout}\n{proc.stderr}")

        deadline = time.time() + 90
        while time.time() < deadline:
            if status_json.exists():
                try:
                    st = json.loads(status_json.read_text(encoding="utf-8"))
                    if st.get("ok") or st.get("error"):
                        break
                except Exception:
                    pass
            time.sleep(1.0)

        if not status_json.exists():
            raise RuntimeError(
                f"Timed out waiting for Rhino script completion.\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
            )

        inner_status = json.loads(status_json.read_text(encoding="utf-8"))
        if not inner_status.get("ok") or not output_path.exists():
            raise RuntimeError(
                f"Rhino inner script stopped at step '{inner_status.get('step')}':\n{inner_status.get('error')}\n{inner_status.get('traceback', '')}"
            )

    post_sha256 = sha256_file(model_path)
    if post_sha256 != pre["source_sha256"]:
        raise RuntimeError("Source .3dm SHA256 changed unexpectedly!")

    png_info = verify_png(output_path, (width, height))
    report = {
        "status": "PASS",
        "runtime": "Google Antigravity + Rhino 8.5.24072.13001 + RhinoRenderCycles.rhp",
        "pipe": pipe,
        "model": str(model_path),
        "source_sha256": post_sha256,
        "view": args.view,
        "output_png": str(output_path),
        "png_verification": png_info,
        "material_overrides": list(material_overrides.keys()),
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
