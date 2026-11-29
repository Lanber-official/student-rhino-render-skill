# Task Definition Card｜任务定义卡（Path A × Google Antigravity）

> **Status｜状态**：`CONFIRMED — Signed Off by User at S3 (2026-11-28)`  
> **Confirmed Item｜已确认项**：`1. Goal｜目标`（`[Confirmed by User]`）及 `<skill-name>`（`rhino-spatial-render`）与 `2. Trigger`–`10. Failure`（Batch 1–3 全部 `[Confirmed by User]`）  
> **Runtime Target｜运行环境**：`Google Antigravity` + `Rhino 8.5 (8.5.24072.13001)` + `RhinoRenderCycles.rhp`（`NVIDIA GeForce RTX 4060 Laptop GPU (Cuda)`）  
> **Phase 1 Baseline｜阶段 1 基线**：`examples/input/waterfront-pavilion.3dm`（只读不可变，SHA256 `1D10413A...`）& `examples/output/trial-01.png`（`1280×800` RGBA）

---

## 0. Recommended Skill Identifier｜建议 Skill 名称（Batch 1 确认）

- **Primary Recommendation｜主推荐 `[Confirmed by User]`**：`rhino-spatial-render`
  - **格式合规**：20 个字符，仅包含小写 ASCII 字母与单连字符（符合 `^[a-z0-9]+(-[a-z0-9]+)*$` 及 `agentskills.io` 1–64 字符规范）。
  - **目录映射**：阶段 3 确认后将落盘于 `.agents/skills/rhino-spatial-render/SKILL.md`（文件夹名与 YAML `name: rhino-spatial-render` 严格一致）。
  - **命名理由**：按 Doc1 §四“可迁移/可复用”原则不写死单个模型名称，同时与课程示例名（`view-to-render`、`spatial-view-render`）明确区分，避免照搬或命名冲突。
- **Alternatives for S3 Choice｜备选名称（供 S3 切换）**：
  - `waterfront-pavilion-render`（26 chars — 更聚焦当前滨水亭基线项目）
  - `rhino-cycles-view`（17 chars — 更强调 Rhino Cycles 多视图工作流）

---

## 1. One-Sentence Synthesis Check｜一句话任务定义（Doc1 §三）

> **当用户提供**一份可读取的 Rhino `.3dm` 空间模型（如 `examples/input/waterfront-pavilion.3dm`）、指定的有效 `NamedView`（覆括 `Perspective_Main`、`AXO_Iso`、`Plan_Top`、`Section_AA` 中至少 3 类不同视图类型且保留落地人物 `H1–H3`）以及仅针对 `02_Variable::*` 可变图层的材质/日照/分辨率参数时，本 Skill 调用本地已核查的 `Rhino 8.5`、`RhinoCode`（动态 `rhinocode_remotepipe_<PID>`）与 `RhinoRenderCycles.rhp`（CUDA）在不覆盖源 `.3dm` 且严格锁定 `01_Locked::*` 几何/相机/空间锚点的前提下输出不覆盖旧图的版本化 PNG，并通过 Python（`rhino3dm` + `Pillow`）自动核验文件可打开性、分辨率、锁定无漂移与人物尺度/落点/遮挡约束后诚实报告结果。

---

## 2. Summary Matrix｜十项任务定义总览表

| # | Field｜字段 | Batch | Confirmation Status | Summary｜核心定义摘要 |
|---:|---|---|---|---|
| 1 | **Goal｜目标** | Confirmed | `[Confirmed by User]` | 覆盖 `Perspective_Main / AXO_Iso / Plan_Top / Section_AA` 中至少 3 类不同视图类型与落地人物，锁定 `01_Locked::*` 与相机，仅修改 `02_Variable::*` 材质/光照/分辨率，用 Rhino 8.5 Cycles 输出不覆盖旧图的 PNG 并自动核验。 |
| 2 | **Trigger｜适用场景** | Batch 1 | `[Confirmed by User]` | 用户提供 `.3dm` 模型、有效 `NamedView` 与允许范围内的材质/光照/分辨率要求（含显式调用 `/rhino-spatial-render` 或匹配的自然语言 Rhino 出图请求）。 |
| 3 | **Exclusions｜不适用** | Batch 1 | `[Confirmed by User]` | 排除从零建模、修改 `01_Locked::*` 几何/相机、结构/采光数值仿真、无 `.3dm` 的纯文生图（Path B）、覆写原 `.3dm` 及展签/PPT 文案等非渲染任务。 |
| 4 | **Inputs｜输入** | Batch 2 | `[Confirmed by User]` | **必需**：可读 `.3dm` 路径、有效 `NamedView`（全套交付需覆盖 `>=3` 类视图）、`02_Variable::*`/日照目标设定（或基线确认）；**可选**：16:10 分辨率、Cycles 采样数、非覆盖输出路径。 |
| 5 | **Tools｜工具** | Batch 2 | `[Confirmed by User]` | `Rhino.exe` (`8.5.24072.13001`)、`RhinoCode.exe`（动态管道 `rhinocode_remotepipe_<PID>` + COM/RhinoCommon 回退）、`RhinoRenderCycles.rhp`（RTX 4060 CUDA）、`D:\anaconda\python.exe`（`rhino3dm 8.35.0`、`pillow 12.3.0` 等）。严禁捏造未验证 MCP。 |
| 6 | **Fixed｜必须保留** | Batch 2 | `[Confirmed by User]` | 源 `.3dm` 字节不变；9 个 `01_Locked::*` 图层几何/坐标/材质锁定；4 个 `NamedViews` 相机与投影不变；`H1–H3` 人物落点/姿态/尺度/投影/不遮挡 `Entrance_E1`；`99_Tools::Section_Clip_AA` 仅在 `Section_AA` 临时启用。 |
| 7 | **Variable｜允许改变** | Batch 2 | `[Confirmed by User]` | 目标 `NamedView` 选择；`02_Variable::Pavilion_Canopy_Louvers`（17 Breps）与 `02_Variable::Promenade_Paving_Accent`（2 Breps）材质（`Context_Props` 当前 0 对象）；Sun/Skylight；16:10 分辨率与采样数；非覆盖输出文件名。 |
| 8 | **Outputs｜输出** | Batch 3 | `[Confirmed by User]` | `examples/output/` 下不覆盖旧图的 PNG（`run-01.png`、`run-02.png` 等，绝不覆盖 `trial-01.png`）+ 含运行环境、视图、参数、文件属性与逐项 `PASS/FAIL` 的执行报告。 |
| 9 | **Acceptance｜合格线** | Batch 3 | `[Confirmed by User]` | 5 项硬核验全部通过：PNG 存在且可打开/非空白/尺寸正确；源 `.3dm` 与 `01_Locked::*`/相机零漂移；`Section_AA` 剖切与非剖视图完整；目标变量生效；`H1–H3` 6 项人物/锚点核对通过。 |
| 10 | **Failure｜失败处理** | Batch 3 | `[Confirmed by User]` | 缺 `.3dm`、无效 `NamedView`、越界改 `01_Locked::*`、空可变图层无几何、Rhino/Cycles 断开或 PNG 损坏时立即中止并报具体原因，严禁伪造 PNG 或虚报成功。 |

---

## 3. Detailed Specification (10 Fields)｜十项详细定义

### Confirmed Baseline｜已确认项

#### 1. `Goal｜目标` `[Confirmed by User]`
- **English**: Given a valid Rhino 8.5 `.3dm` scene (baseline: `examples/input/waterfront-pavilion.3dm`) containing calibrated `NamedViews`, locked architectural/site/figure layers, and unlocked variable layers, execute real Rhino 8.5 Cycles (`RhinoRenderCycles.rhp`) renders covering at least 3 distinct view types among `Perspective_Main`, `AXO_Iso`, `Plan_Top`, and `Section_AA` (preserving grounded human figures `H1–H3`), strictly locking `01_Locked::*` geometry and camera parameters, modifying only `02_Variable::*` materials, Sun/Skylight, and render resolution/samples, outputting non-overwriting versioned PNGs under `examples/output/`, and running automated read-only verification before reporting completion.
- **中文**：基于真实的 Rhino 8.5 `.3dm` 空间模型（基线为 `examples/input/waterfront-pavilion.3dm`），在严格锁定 `01_Locked::*` 几何/图层及预设 `NamedViews` 相机参数、仅调整 `02_Variable::*` 可变材质、日光/天光与渲染分辨率/采样数的前提下，覆盖 `Perspective_Main / AXO_Iso / Plan_Top / Section_AA` 中至少 3 类不同空间视图类型并呈现真实落地人物（`H1–H3`），调用 Rhino 8.5 内置 Cycles（`RhinoRenderCycles.rhp`）输出不覆盖旧图的 PNG 文件，并自动核验文件有效性、尺寸、锁定约束与人物/锚点完整性。

---

### Batch 1 — Skill Identity & Scope｜身份与适用边界 `[Confirmed by User]`

*(本批包含 `<skill-name>`、`2. Trigger｜适用场景`、`3. Exclusions｜不适用`)*

#### 2. `Trigger｜适用场景` `[Confirmed by User]`
- **English**: Activate when the user provides a readable Rhino `.3dm` file path (default baseline: `examples/input/waterfront-pavilion.3dm`) and requests rendering one or more valid `NamedViews` (`Perspective_Main`, `AXO_Iso`, `Plan_Top`, `Section_AA`) with specified material changes on `02_Variable::*` layers, Sun/Skylight adjustments, or resolution/sample settings in Google Antigravity using the Rhino 8.5 Cycles workflow—whether via explicit Skill invocation (`$rhino-spatial-render` / `/rhino-spatial-render`) or matching natural-language Rhino 3D spatial rendering requests.
- **中文**：当用户在 Google Antigravity 中提供可读的 Rhino `.3dm` 模型路径（默认基线：`examples/input/waterfront-pavilion.3dm`），并要求基于预设 `NamedViews`（`Perspective_Main`、`AXO_Iso`、`Plan_Top`、`Section_AA`）执行真实 Cycles 渲染，同时给定 `02_Variable::*` 图层材质更换、Sun/Skylight 调整或分辨率/采样参数时触发（包括显式调用 `/rhino-spatial-render` 或等价的自然语言 Rhino 空间出图请求）。

#### 3. `Exclusions｜不适用` `[Confirmed by User]`
- **English**: Explicitly excluded:
  1. Creating, remodeling, or editing 3D geometry/topology from scratch (including adding/moving structural members, terrain, trees, or human figures).
  2. Modifying geometry, coordinates, visibility, or materials on any `01_Locked::*` layer, or altering `NamedViews` camera position, target, focal length, or projection type.
  3. Structural engineering, daylight/energy simulation calculations, or CAD/BIM documentation exports.
  4. Pure text-to-image or generative AI style transfer without a `.3dm` 3D scene (Path B).
  5. Overwriting the source `.3dm` model in place or replacing prior output PNGs (`trial-01.png` / earlier `run-*.png`).
  6. Non-rendering tasks (e.g., exhibition label writing, PPT drafting, or unrelated text generation).
- **中文**：明确排除以下任务：
  1. 从零三维建模或增删/移动模型几何体（含结构、地形、树木或人物位置修改）；
  2. 修改任何 `01_Locked::*` 图层的几何、坐标、可见性或材质，或篡改 `NamedViews` 相机位置、目标点、焦距与投影方式；
  3. 结构受力分析、采光/能耗物理仿真或施工图导出；
  4. 无 `.3dm` 三维模型的纯文生图或 AI 概念重绘（Path B）；
  5. 原位覆写输入 `.3dm` 模型或覆盖历史渲染 PNG（如 `trial-01.png` 或已有 `run-*.png`）；
  6. 与 Rhino 渲染无关的任务（如撰写展签、制作汇报 PPT 文案等）。

---

### Batch 2 — Technical Contract: Inputs, Tools & Constraints｜技术契约（输入、工具与固定/可变边界） `[Confirmed by User]`

*(本批包含 `4. Inputs｜输入`、`5. Tools｜工具`、`6. Fixed｜必须保留`、`7. Variable｜允许改变`)*

#### 4. `Inputs｜输入` `[Confirmed by User]`
- **Mandatory Inputs｜必需输入**：
  1. **`.3dm` Model Path**：可读取的 Rhino `.3dm` 文件路径（基线：`examples/input/waterfront-pavilion.3dm`；自动化运行时必须使用工作副本或仅在内存临时修改后丢弃，严禁回写源文件）。
  2. **Target `NamedView`(s)**：模型中真实存在的命名视图名称（基线模型含 `Perspective_Main`、`AXO_Iso`、`Plan_Top`、`Section_AA`）。注意课程视图覆盖规则（Doc2）：两张透视只算 1 类视图类型，课程整套交付须覆盖 `Plan / Section / Elevation / AXO / Perspective` 中 **至少 3 类不同视图类型**。
  3. **Appearance / Lighting Spec**：对 `02_Variable::*` 材质、Sun（高度角/方位角）或 Skylight 的明确目标要求（或显式确认沿用模型基线参数出图）。
- **Optional Inputs｜可选输入**：
  1. **Resolution**：16:10 画幅分辨率（默认 `1280×800`；推荐档位 `960×600`、`1280×800`、`1920×1200`）。
  2. **Cycles Samples**：渲染采样数（默认 `96` samples）。
  3. **Output Path / Prefix**：非覆盖输出 PNG 路径或前缀（默认置于 `examples/output/` 下，自动递增为 `run-01.png`、`run-02.png` 等）。
  4. **Reference Notes**：材质颜色/粗糙度或光照时段说明。

#### 5. `Tools｜工具` `[Confirmed by User]`
仅允许使用阶段 1 本机实测存在并验证通过的工具，**严禁捏造未验证的 Rhino MCP 工具名**：
- **Rhino 8 Host**：`C:\Program Files\Rhino 8\System\Rhino.exe`（实测版本 `8.5.24072.13001`）
- **Rhino Automation Bridge**：`C:\Program Files\Rhino 8\System\RhinoCode.exe`（`8.5.24072.13001`），通过运行时动态发现当前活体进程的命名管道 `rhinocode_remotepipe_<PID>` 连接（阶段 1 曾实测进程管道 `rhinocode_remotepipe_47116`，不可在脚本中写死 `47116`）；当未发现活动管道时允许通过 RhinoCommon / COM（`Rhino.Application`）启动或回退并记录真实接口。
- **Render Engine**：`C:\Program Files\Rhino 8\Plug-ins\RhinoRenderCycles.rhp`（`8.5.24072.13001`，Rhino 8 内置 Cycles，GPU 设备 `NVIDIA GeForce RTX 4060 Laptop GPU (Cuda)`）。
- **Python Verification & Inspection Runtime**：`D:\anaconda\python.exe`（`Python 3.13.9`）：
  - `rhino3dm 8.35.0`：用于无 Rhino UI 时的只读 `.3dm` 预检（版本、单位、包围盒、17 图层、144 对象、4 个 `NamedViews`、基础 `RenderSettings`）。**已实测边界**：`rhino3dm 8.35.0` 访问 `rs.Sun` / `rs.Skylight` / `rs.GroundPlane` / `rs.SpecificViewport` / `rs.RdkXml` 会触发原生退出（exit code 1），故 Sun/Skylight 读写必须在活体 `RhinoCommon` / `RhinoCode` 中执行。
  - `pillow 12.3.0`：用于输出 PNG 的打开校验、尺寸核对、通道与非空白像素方差检查。
  - `python-pptx 1.0.2`、`pymupdf 1.28.2`：已验证安装于本机环境（仅课程汇报/文档检查辅助，非渲染核心链路）。

#### 6. `Fixed｜必须保留` `[Confirmed by User]`
1. **Input `.3dm` File Immutability｜源文件不可变**：
   - `examples/input/waterfront-pavilion.3dm`（`2,091,468` B，SHA256 `1D10413A...`）在任何渲染运行前后必须保持字节完全一致；必须在副本上操作或在渲染后丢弃文档未保存修改，严禁覆盖原 `.3dm`。
2. **Model Reusability Schema Rule｜跨模型复用约束（Doc1 §四）**：
   - Skill 逻辑不得将单次作业的对象总数（如 `144`）写死为所有模型的硬编码前提，而应动态读取当前 `.3dm` 的 `01_Locked::*`、`02_Variable::*`、`99_Tools::*` 图层与 `NamedViews` 架构；针对本基线模型 `waterfront-pavilion.3dm`，严格执行以下锁定清单。
3. **Locked Layers (`01_Locked::*`, 9 Child Layers)｜锁定图层与几何（基线共 124 个几何体）**：
   - `01_Locked::Site_Water` [2 Breps]
   - `01_Locked::Site_Ground` [8 Breps]
   - `01_Locked::Waterfront_Guardrail` [16 Breps]
   - `01_Locked::Deck_D1_And_Steps` [5 Breps]
   - `01_Locked::Entrance_E1` [4 Breps]
   - `01_Locked::Pavilion_P1_Structure` [14 Breps]
   - `01_Locked::Bench_B1` [3 Breps]
   - `01_Locked::Planters_And_Trees` [23 Breps]
   - `01_Locked::Human_Figures` [49 Breps，全部采用 `MaterialFromObject`]
   - 上述图层名称、锁定状态、几何体坐标、总体包围盒 `Min=(-24, -20, -1.2)` m 至 `Max=(24, 24, 11.6)` m 及原始材质均不得改动。
4. **Calibrated `NamedViews` Cameras｜预设相机参数**：
   - `Perspective_Main`（透视，35mm 焦距 `30.0`，相机 `(-11.2, -11.4, 2.15)`，目标 `(0.4, 2.4, 1.45)`）
   - `AXO_Iso`（平行轴测，35mm 焦距 `1.5`，相机 `(-18, -18, 15.5)`）
   - `Plan_Top`（平行顶视平面，35mm 焦距 `1.4118`，相机 `(0, 2.5, 30)`）
   - `Section_AA`（平行剖面，35mm 焦距 `2.5263`，相机 `(-18, 2.2, 1.6)`）
   - **Section Clip Guard**：`99_Tools::Section_Clip_AA`（含 1 个参考 `Surface` 对象 `Section_Clip_AA_Plane` 于 `X=0.0`）默认隐藏（`Visible=False`），**仅在渲染 `Section_AA` 时临时启用**（阶段 3 自动化可在不修改锁定几何且不写回源 `.3dm` 的前提下显示该参考面并/或沿 `X=0.0` 临时激活 Rhino 原生 `ClippingPlane` 执行真实剖切）；渲染 `Perspective_Main`、`AXO_Iso`、`Plan_Top` 时必须保持隐藏与未剖切状态。
5. **Grounded Human Figures & Cross-View Spatial Anchors｜人物与跨图锚点约束（Doc2 6 项可核验标准）**：
   - **人物清单**：`H1`（站立，16 Breps，鞋底 `Y=[6.359, 6.691]`、`Z=0.000` m 落于 `E1_Walkway_Axis`（`01_Locked::Entrance_E1`，`Y=[6.200, 24.000]` m），位于 `E1_Threshold_Step` 北侧）、`H2`（坐姿，17 Breps，鞋底 `Z=0.150` m 落于 `D1_Upper_Platform`，臀部 `Z=[0.600, 0.740]` m 坐于 `B1_Timber_Seat`）、`H3`（行走，16 Breps，鞋底 `Z=-0.150` m 落于 `D1_Step_2`）。
   - **6 项必检维度**：① 人物落点（无悬空或穿模台阶）；② 人物姿态（站/坐/行与所在平台/座椅功能匹配）；③ 人物尺度（站/行身高 `H1 = 1.71 m` [`Z=[0.000, 1.711]`]、`H3 = 1.69 m` [`Z=[-0.150, 1.542]`]，坐姿 `H2` 垂直跨度 `1.29 m` [世界 `Z=[0.150, 1.442]`，足落 `D1_Upper_Platform`、坐于 `B1_Timber_Seat`]，均与公制构筑物一致）；④ 人物投影（随透视/平行投影正确成像）；⑤ 人物遮挡（不遮挡 `Entrance_E1` 入口动线与核心构筑物边界）；⑥ 跨图锚点（岸线 `Site_Water`/`Site_Ground`、`Deck_D1_And_Steps`、`Entrance_E1`、`Bench_B1`、树干位置在多视图间一致）。

#### 7. `Variable｜允许改变` `[Confirmed by User]`
仅允许在以下白名单范围内受控修改：
1. **Target `NamedView` Selection**：从当前模型有效 `NamedViews` 中选择（`Perspective_Main`、`AXO_Iso`、`Plan_Top`、`Section_AA`），并仅在 `Section_AA` 时临时启用 `99_Tools::Section_Clip_AA`（及沿 `X=0.0` 的临时 Rhino 原生剖切，不写回源 `.3dm`）。
2. **Materials on `02_Variable::*` Layers ONLY**：
   - `02_Variable::Pavilion_Canopy_Louvers`（17 个格栅 Brep，基线材质 `Mat_Timber_Cedar_Louvers`）
   - `02_Variable::Promenade_Paving_Accent`（2 个铺装 Brep，基线材质 `Mat_Stone_Slate_Promenade`）
   - `02_Variable::Context_Props`（**重要核查说明**：基线 `.3dm` 中该图层存在且未锁定、`RenderMaterialIndex=10`，但当前包含 **0 个几何对象**；因此 T2 单变量测试与常规材质切换应作用于有几何体的 `Pavilion_Canopy_Louvers` 或 `Promenade_Paving_Accent`，若目标指定空图层 `Context_Props` 且无几何体则应先提示无对象或拒绝空操作）。
3. **Sun & Skylight Parameters**：Rhino Sun 高度角/方位角（基线西南午后：`Altitude 36°`、`Azimuth 220°`）与 Skylight 开关/强度。
4. **Render Quality & Output Naming**：16:10 输出分辨率（默认 `1280×800`）、Cycles 采样数（默认 `96` samples）及非覆盖输出 PNG 文件名。

---

### Batch 3 — Outputs, Acceptance & Failure Handling｜输出、合格线与失败处理 `[Confirmed by User]`

*(本批包含 `8. Outputs｜输出`、`9. Acceptance｜合格线`、`10. Failure｜失败处理`)*

#### 8. `Outputs｜输出` `[Confirmed by User]`
1. **Rendered Image File(s)**：
   - 格式：`.png`（RGBA）。
   - 存放目录与命名：`examples/output/` 下采用不覆盖旧图的版本化命名（例如 `run-01.png`、`run-02.png`、`run-01-v2.png` 或 `<view>_<tag>.png`）。**严禁覆盖**阶段 1 基线 `examples/output/trial-01.png` 或任何已存在的 `run-*.png`。
2. **Structured Execution Summary**：
   - 每次执行向用户返回结构化记录，明确包含：调用的 Skill 路径、运行环境（`Google Antigravity + Rhino 8.5.24072.13001 + RhinoRenderCycles.rhp`）、输入 `.3dm` 路径与 SHA256、目标 `NamedView`、实际应用的 `02_Variable::*` 材质/Sun/分辨率参数、实际输出 PNG 路径与字节大小/像素尺寸，以及 5 项合格线核验状态（`PASS / FAIL`）。

#### 9. `Acceptance｜合格线` `[Confirmed by User]`
每次出图必须通过以下 5 项可量化核验后方可声明完成（禁止使用“画面专业”“风格统一”等不可测形容词）：
1. **File & Format Check｜文件存在与格式核验**：输出 PNG 在磁盘实际存在、`bytes > 0`、`Pillow` (`Image.open()` + `verify()`) 正常解码无报错、像素宽高严格等于请求尺寸（默认 `1280×800`）、图像像素方差非零（非全黑/全白/纯透明空白帧）。
2. **Source & Lock Integrity｜源文件与锁定层零漂移**：执行前后对比确认 `examples/input/waterfront-pavilion.3dm` 的 SHA256 与修改时间完全未变；`rhino3dm`/运行时核对确认 9 个 `01_Locked::*` 图层仍为 `Locked=True`、对象数量与包围盒无变化，且 4 个 `NamedViews` 相机与投影参数未改变。
3. **View Type & Section Accuracy｜视图投影与剖切正确**：输出构图与请求 `NamedView` 投影一致（`Perspective_Main` 为透视，`AXO_Iso / Plan_Top / Section_AA` 为平行投影）；`Section_AA` 正确启用 `99_Tools::Section_Clip_AA`（及沿 `X=0.0` 的临时剖切），其余 3 视图保持未剖切完整状态。整套交付满足 `>= 3` 类不同视图类型。
4. **Target Variable Effective｜受控变量真实生效**：相对于基线 `trial-01.png`（或 T1），所请求的 `02_Variable::*` 材质替换、Sun 方位/高度变化或分辨率变化在渲染参数日志与视觉画面中均可验证生效。
5. **Human Figures & Anchor Check｜人物与跨图锚点完整**：可见人物（`H1–H3`）及核心空间锚点（`Entrance_E1`、`Deck_D1_And_Steps`、`Bench_B1`、岸线与树干）在画面中满足落点接地、姿态匹配、尺度合理、投影正确且未遮挡 `Entrance_E1` 入口动线。

#### 10. `Failure｜失败处理` `[Confirmed by User]`
遇到以下任一异常条件时，Skill **必须立即中止渲染流程、输出明确故障原因与缺失/冲突项，严禁生成占位/伪造 PNG、严禁复用 `trial-01.png`、严禁报告成功**：
1. **Missing or Unreadable `.3dm`**：输入 `.3dm` 路径不存在、无法读取或损坏。
2. **Invalid `NamedView`**：请求的 `NamedView` 不在当前模型中（中止并列出模型内真实可用的 `NamedViews`：`Perspective_Main`、`AXO_Iso`、`Plan_Top`、`Section_AA`）。
3. **Out-of-Scope or Locked Target**：用户要求建模、修改任何 `01_Locked::*` 图层（几何/人物/材质）、改动 `NamedViews` 相机或执行 `Exclusions` 内任务（拒绝执行并说明锁定范围与可修改的 `02_Variable::*` 图层）。
4. **Empty Variable Layer / Invalid Parameter**：请求的 `02_Variable::*` 图层下包含 `0` 个对象（如当前空的 `02_Variable::Context_Props`）、材质参数非法或分辨率/采样数无效（中止并报告真实对象计数）。
5. **Runtime / Tool Disconnected**：未检测到可执行的 `Rhino.exe`、`RhinoCode.exe` 活动管道（`rhinocode_remotepipe_<PID>`）/ COM 接口或 `RhinoRenderCycles.rhp` 不可用。
6. **Render Failure or Verification Fail**：Cycles 渲染报错/超时、目标输出文件已存在（冲突）、PNG 未生成/0 字节/损坏，或 Q9 任一核验未通过（如实标记 `FAIL` / `UNFINISHED` 并保留日志用于排查）。

---

## 4. Phase 1 Verified Reference Appendix｜阶段 1 实测核验附录

### 4.1 Preserved Phase 1 Baseline Files (Read-Only, Byte-Identical)
| Relative Path | Bytes | LastWriteTimeUtc | SHA256 | Verified Metadata |
|---|---:|---|---|---|
| `examples/input/waterfront-pavilion.3dm` | `2,091,468` | `2026-11-27T14:51:13.6180992Z` | `1D10413A93A4C6022C0CA4130D744A0FEA55FE396985B1EE4AC3F6BD5AFBC693` | Rhino 8 (`ArchiveVersion: 80`, Rhino 8.5 build 2024-03-12), `UnitSystem.Meters`, `144` valid geometries (`143 Brep`, `1 Surface`), BBox `(-24,-20,-1.2)..(24,24,11.6)` |
| `examples/output/trial-01.png` | `576,815` | `2026-11-27T14:51:31.2557271Z` | `29586E2CB908E62EC806F29DEB08C07038945871C1A6331E99869A09EB6C97A8` | PNG `1280×800`, `RGBA`, `dpi` metadata |
| `evidence/01_rhino_readonly_check.png` | `580,994` | `2026-11-27T15:20:51.1299195Z` | `656B14E07106818B3C293F54D5394CCA911974B5F72CE140EA0519F0713A2023` | PNG `1024×613`, `RGB` (S1) |
| `evidence/02_first_real_render_trial.png` | `234,127` | `2026-11-27T15:20:51.1524094Z` | `3950A42BDD8445699449955EE07AA6A9F7AF1314C42BCA18822531019EDC9006` | PNG `1024×724`, `RGB` (S2) |

### 4.2 Complete Layer Table (`waterfront-pavilion.3dm`, 17 Layers)
| Index | FullPath | Visible | Locked | RenderMaterialIndex | Object Count | Role |
|---:|---|:---:|:---:|:---:|---:|---|
| 0 | `Default` | `True` | `False` | `-1` | `0` | Unused default |
| 1 | `01_Locked` | `True` | `True` | `-1` | `0` | Locked parent |
| 2 | `01_Locked::Site_Water` | `True` | `True` | `0` | `2` | Locked water basin & surface |
| 3 | `01_Locked::Site_Ground` | `True` | `True` | `1` | `8` | Locked site ground & plaza |
| 4 | `01_Locked::Waterfront_Guardrail` | `True` | `True` | `2` | `16` | Locked guardrail |
| 5 | `01_Locked::Deck_D1_And_Steps` | `True` | `True` | `3` | `5` | Locked deck & steps |
| 6 | `01_Locked::Entrance_E1` | `True` | `True` | `4` | `4` | Locked entrance & threshold |
| 7 | `01_Locked::Pavilion_P1_Structure` | `True` | `True` | `5` | `14` | Locked pavilion primary structure |
| 8 | `01_Locked::Bench_B1` | `True` | `True` | `6` | `3` | Locked bench |
| 9 | `01_Locked::Planters_And_Trees` | `True` | `True` | `7` | `23` | Locked planters & trees |
| 10 | `01_Locked::Human_Figures` | `True` | `True` | `-1` | `49` | Locked figures `H1–H3` (`MaterialFromObject`) |
| 11 | `02_Variable` | `True` | `False` | `-1` | `0` | Variable parent |
| 12 | `02_Variable::Pavilion_Canopy_Louvers` | `True` | `False` | `8` | `17` | Active variable louvers |
| 13 | `02_Variable::Promenade_Paving_Accent` | `True` | `False` | `9` | `2` | Active variable paving accent |
| 14 | `02_Variable::Context_Props` | `True` | `False` | `10` | **`0`** | Variable placeholder (currently 0 objects) |
| 15 | `99_Tools` | `False` | `False` | `-1` | `0` | Tool parent (hidden) |
| 16 | `99_Tools::Section_Clip_AA` | `False` | `False` | `-1` | `1` | Reference `Surface` `Section_Clip_AA_Plane` (`X=0.0`; `Section_AA` only, may pair with temp native Rhino clipping along `X=0.0`) |

### 4.3 Verified `NamedViews` (4 Views)
| Index | Name | Projection | 35mm Lens | CameraLocation | TargetPoint | View Type Category |
|---:|---|---|---:|---|---|---|
| 0 | `AXO_Iso` | Parallel | `1.5` | `(-18, -18, 15.5)` | `(40.6257, 47.0681, -31.8516)` | `AXO` |
| 1 | `Plan_Top` | Parallel | `1.4118` | `(0, 2.5, 30)` | `(0, 2.5, -69.5641)` | `Plan` |
| 2 | `Section_AA` | Parallel | `2.5263` | `(-18, 2.2, 1.6)` | `(81.5641, 2.2, 1.6)` | `Section` (uses `Section_Clip_AA`) |
| 3 | `Perspective_Main` | Perspective | `30.0` | `(-11.2, -11.4, 2.15)` | `(0.4, 2.4, 1.45)` | `Perspective` |

### 4.4 Verified RDK PBR Materials & Baseline Lighting (`waterfront-pavilion.3dm`)
- **17 RDK PBR `RenderContent` Materials** (type GUID `5a8d7b9b-cdc9-49de-8c16-2ef64fb097ab`):
  `Mat_Concrete_Plaza`, `Mat_Stone_Entrance`, `Mat_Timber_Cedar_Deck`, `Mat_Timber_Cedar_Louvers`, `Mat_Stone_Slate_Promenade`, `Mat_Steel_Dark_Brushed`, `Mat_Water_Clear`, `Mat_Basin_Bed`, `Mat_Grass_Lawn`, `Mat_Tree_Trunk`, `Mat_Tree_Foliage`, `Mat_Human_Skin`, `Mat_Human_H1_Top`, `Mat_Human_H2_Top`, `Mat_Human_H3_Top`, `Mat_Human_Trousers_Dark`, `Mat_Human_Trousers_Sand`.
- **Baseline Lighting & RenderSettings**:
  - Sun: SW afternoon (`Altitude 36°`, `Azimuth 220°`), `Skylight` enabled (verified via Phase 1 S1 live RhinoCommon check).
  - Safe `RenderSettings`: `NamedView='Perspective_Main'`, `ImageDpi=72.0`, `BackgroundColorTop=(205,224,242,255)`, `BackgroundColorBottom=(236,240,244,255)`, Cycles `96 samples` (`NVIDIA GeForce RTX 4060 Laptop GPU (Cuda)`).

---

## 5. S3 Checkpoint & Phase Gate Notice｜S3 确认卡点与后续阶段边界

- **Current Gate｜当前状态**：**Phase 2 — S3 Confirmed by User (`同意` at 2026-11-28 08:41)**，已解锁进入阶段 3（编写与审阅 `.agents/skills/rhino-spatial-render/SKILL.md`）。
- **S3 Screenshot Note｜S3 截图留档提示**：用户已确认可待全部流程完成后统一截取 `evidence/03_task_definition_decisions.png`（本文件定稿后不会被后续阶段覆盖）。
