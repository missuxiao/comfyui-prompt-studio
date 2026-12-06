# ComfyUI Prompt Studio

[English](README.md) | [更新日志 (Changelog)](CHANGELOG.md) | [快速上手](#快速上手)

**ComfyUI Prompt Studio** 是一个面向图像生成工作流的 Agent Skill，用于将一句话灵感、旧提示词、参考图或失败出图，转化为可直接复制使用、具备明确审美表达的提示词。

它将**视觉构思与审美决策**和**模型语法转译**解耦，同一套画面构思可按需转译为 **Anima**、**Krea 2**、**MOSS-Image**、**FLUX**、**SDXL** 等模型版本，无需依赖 ComfyUI 节点、生图服务或外部改词 API。

---

## 动漫对照 · Krea 2 创意改写

| 改写前 | 改写后 |
| --- | --- |
| ![改写前](assets/krea2-anime-before.png) | ![改写后](assets/krea2-anime-after.png) |

两组提示词都保留短发角色、透明雨伞和海边车站。改写明确了左侧人物、向远处延伸的斜向铁轨，以及伞缘的暖色逆光和站台的蓝灰阴影。

示例由 Xiao 提供。两图均用同一 ComfyUI 工作流和 Krea 2 Turbo FP8，种子 100，1088 × 1456，Euler / simple，8 步，CFG 1.0。两组均关闭 LoRA 和提示词扩写。

### 改写前

```text
1girl, solo, short hair, holding umbrella, clear umbrella, train platform, ocean in background, sunset, anime style, windy, quiet mood
```

### 改写后

```text
anime style, 1girl, solo, short hair blowing in the sea breeze, holding a clear umbrella, wide shot of a seaside train platform, girl standing on the left third of the frame, railway tracks running diagonally from the lower right toward the distant end of the platform, open sea visible beyond the tracks, low sunset behind the girl, thin amber light along the edge of the umbrella and her windblown hair, a faint glint on the rails, platform in soft blue-gray shadow, quiet mood
```

---

## 核心功能

- **5 类独立入口路由，严禁混跑（`SKILL.md`）**
  - **A. 新想法生成**：从一句灵感或模糊需求出发，确立高辨识度视觉方案。
  - **B. 创意改写**：在保留锁定主体与物件的前提下，重塑光影情绪、色彩关系、构图张力与媒介质感。
  - **C. 保守优化**：严格隔离并锁定原构图、主体、风格及未授权段落，仅修语法、清理未锁定空洞词或做指定局部微调。
  - **D. 参考图反推与借鉴**：严格区分「忠实反推」（仅描述可见事实）与「借鉴再创作」（按 `观察 → 可迁移决定 → 适用限制` 提取）。
  - **E. 失败出图诊断**：区分提示词冲突与采样/种子/参考图权重等工作流问题，给出单一可复核改动与固定种子对照方案。
- **四大审美维度与空洞词拦截（`references/art-direction.md`）**
  - 覆盖**色彩关系**、**光影情绪**、**构图张力**（何时遵循 vs 打破网格）与**媒体纹理**（具体物理媒介痕迹）。
  - 拦截 `8k`、`masterpiece`、`ultra detailed`、`cinematic lighting` 等未锁定空洞词，替换为看得见的物理决定。
- **「1 主版本 + 2 一句话微调钩子」交付机制**
  - 在创意类路由（A、B 及 D 借鉴再创作）中，输出 1 段可复制主提示词后附带 2 个一句话微调方向，兼顾克制篇幅与审美探索空间。
- **多模型语法适配（`references/models.md`）**
  - **Anima**：标签顺序、Gelbooru/Danbooru 拼写核对与自然语言空间/光区绑定。
  - **Krea 2**：连贯自然语言描述、材质细节与封面留字区控制。
  - **MOSS-Image**：支持 Caption 与像素级 Layout JSON 编译（`scripts/compile_moss_prompt.py`），支持 `summary.canvas`（`single` / `multi_panel` / `collage`）、`palette`、`meta` 与 `tags`。
  - **FLUX（Dev / Schnell）** 与 **SDXL**：自然语言与 `(词:权重)` / `BREAK` 语法边界及条件负面词规范。
- **标签核对与馆藏参考流程（`references/sources.md`、`references/aesthetic-cases.md`）**
  - 支持 Gelbooru、Danbooru API、`danbooru.csv` 本地快照检索及公有领域馆藏参考（美国国会图书馆、史密森尼、芝加哥艺术博物馆），并支持离线降级。

---

## 目录结构

```text
comfyui-prompt-studio/
├── SKILL.md                          # 核心指令、5 类入口路由与交付规范
├── agents/
│   └── openai.yaml                   # Agent 界面元数据
├── references/
│   ├── art-direction.md              # 四大审美维度、空洞词拦截与正反示例
│   ├── aesthetic-cases.md            # 审美对照案例与公有领域馆藏参考
│   ├── models.md                     # Anima / Krea 2 / MOSS-Image / FLUX / SDXL 写法
│   ├── scenarios.md                  # 场景验收样例
│   └── sources.md                    # 标签检索流程与资料库地址
├── scripts/
│   ├── compile_moss_prompt.py        # MOSS-Image Caption/Layout JSON 编译器（支持 UTF-8）
│   └── LICENSE-OpenMOSS.txt          # OpenMOSS 编译脚本的 Apache-2.0 许可
└── tests/
    └── test_compile_moss_prompt.py   # 11 项 MOSS-Image 编译器单元测试
```

---

## 快速上手

### 1. 安装并试用 Skill

在项目根目录打开 PowerShell，安装到当前项目：

```powershell
git clone --depth 1 https://github.com/missuxiao/comfyui-prompt-studio.git .agents/skills/comfyui-prompt-studio
```

在 Bash 中可安装到用户级目录：

```bash
git clone --depth 1 https://github.com/missuxiao/comfyui-prompt-studio.git ~/.agents/skills/comfyui-prompt-studio
```

在安装了 Git 的机器上，从项目根目录运行上面的项目级命令。也可直接[下载当前 main 的 ZIP](https://github.com/missuxiao/comfyui-prompt-studio/archive/refs/heads/main.zip)，将解压后的外层目录改名为 `comfyui-prompt-studio` 并移动到 `.agents/skills/`，确认目录里直接包含 `SKILL.md`。[Releases](https://github.com/missuxiao/comfyui-prompt-studio/releases/latest) 的源码 ZIP 对应其版本标签。

在该项目打开新的 Codex 会话，发送以下任意一句。提示词生成可直接在会话中进行，出图使用你自己的 ComfyUI 工作流。

- `使用 comfyui-prompt-studio，把“暴风雨中的孤独灯塔”写成 FLUX 提示词。`
- `$comfyui-prompt-studio 用 B 创意改写这条 Krea 2 动漫提示词，保留主体和场景：1girl, solo, short hair, holding umbrella, clear umbrella, train platform, ocean in background, sunset, anime style, windy, quiet mood`
- `使用 comfyui-prompt-studio 的 C 保守优化，润色“a red bicycle lean against a brick wall, centered composition, masterpiece”，保留构图和主体。`

### 2. 编译 MOSS-Image Layout 草稿
当需要精确控制文字排版、多格构图或区域配色时，使用编译器校验并生成 MOSS-Image 提示词：

```bash
python scripts/compile_moss_prompt.py draft.json
```

### 3. 运行单元测试
仅依赖 Python 标准库 `unittest`，运行全部 11 项编译器测试：

```bash
python -m unittest discover -s tests -v
```

---

## 许可说明

- 本仓库采用 [MIT 许可](LICENSE)。
- `scripts/compile_moss_prompt.py` 源自 [OpenMOSS/MOSS-Image](https://github.com/OpenMOSS/MOSS-Image)，采用 [Apache-2.0 许可](scripts/LICENSE-OpenMOSS.txt)。
