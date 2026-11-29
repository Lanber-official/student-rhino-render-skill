# SKILL.md Revision Record (S5 Evidence)

- **File**: `.agents/skills/rhino-spatial-render/SKILL.md`
- **Section**: `## Workflow` -> Step `4. Post-Render Verification & Spatial Review`
- **Reason**: 初稿中使用了“画面干净自然（looks clean and natural）”“位置合理（properly placed）”“关键构件（key architectural elements）”等无法通过图像客观判定的笼统表述，经阶段 3 人工审阅后改写为可逐项对照底图与成图核查的具体对象与标准。

## Before (Original Draft)

```markdown
   - Visually inspect the rendered PNG: check that the projection matches the view type, the scene looks clean and natural, materials/lighting match the request, and human figures remain properly placed without blocking key architectural elements.
```

## After (Revised)

```markdown
   - Visually inspect the rendered PNG against the requested view type (`Perspective_Main`, `AXO_Iso`, `Plan_Top`, or `Section_AA` at `X=0.0`): confirm projection matches the `NamedView`, target `02_Variable::*` materials (`Pavilion_Canopy_Louvers` / `Promenade_Paving_Accent`) or Sun angle show visible change compared with `trial-01.png`, grounded figures `H1–H3` remain on their support surfaces (`E1_Walkway_Axis`, `Bench_B1`, `D1_Step_2`) with matching projection, and `01_Locked::Entrance_E1` plus primary circulation remain unobstructed.
```
