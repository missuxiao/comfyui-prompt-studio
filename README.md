# ComfyUI Prompt Studio

[中文文档](README.zh-CN.md) | [Changelog](CHANGELOG.md) | [Quick start](#quick-start)

**ComfyUI Prompt Studio** is an agent skill that turns rough ideas, existing prompts, reference images, or failed renders into ready-to-use, art-directed prompts for ComfyUI and modern image generation models.

It decouples **visual art direction** from **model-specific syntax**, allowing one creative concept to be compiled cleanly for **Anima**, **Krea 2**, **MOSS-Image**, **FLUX**, **SDXL**, and other models—without requiring external ComfyUI nodes, generation APIs, or prompt-rewriting services.

---

## Anime comparison · Krea 2 creative rewrite

| Before | After |
| --- | --- |
| ![Before](assets/krea2-anime-before.png) | ![After](assets/krea2-anime-after.png) |

Both prompts describe a short-haired character with a clear umbrella at a seaside station. The rewrite places her on the left, sends the tracks diagonally into the distance, and specifies warm rim light against blue-gray platform shadows.

Renders by Xiao. Both use the same ComfyUI workflow and Krea 2 Turbo FP8 with seed 100, 1088 × 1456, Euler / simple, 8 steps, and CFG 1.0. LoRA and prompt expansion were off for both renders.

### Before

```text
1girl, solo, short hair, holding umbrella, clear umbrella, train platform, ocean in background, sunset, anime style, windy, quiet mood
```

### After

```text
anime style, 1girl, solo, short hair blowing in the sea breeze, holding a clear umbrella, wide shot of a seaside train platform, girl standing on the left third of the frame, railway tracks running diagonally from the lower right toward the distant end of the platform, open sea visible beyond the tracks, low sunset behind the girl, thin amber light along the edge of the umbrella and her windblown hair, a faint glint on the rails, platform in soft blue-gray shadow, quiet mood
```

---

## Key Features

- **5 Isolated Intent Routes (`SKILL.md`)**
  - **A. New Idea Generation**: Builds high-distinction visual prompts from a single sentence or rough concept.
  - **B. Creative Rewrite**: Restructures lighting, color, composition, and texture while preserving locked subjects and items.
  - **C. Conservative Polish**: Strictly locks original composition, subject, style, and unauthorized segments; only fixes grammar, strips unlocked empty buzzwords, or applies targeted edits.
  - **D. Reference Reverse-Engineering & Adaptation**: Separates factual image-to-prompt extraction from multi-image creative borrowing (`Observation -> Transferable Decision -> Limits`).
  - **E. Failure Diagnosis**: Diagnoses prompt conflicts vs. workflow/sampling/reference-weight issues with a single verifiable fix and fixed-seed comparison.
- **4-Dimensional Aesthetic Kernel (`references/art-direction.md`)**
  - Guides decisions across **Color Relationships**, **Lighting & Mood**, **Compositional Tension**, and **Media & Texture**.
  - Replaces empty buzzwords (`8k`, `masterpiece`, `ultra detailed`, `cinematic lighting`, etc.) with observable physical decisions.
- **1 Primary Prompt + 2 Tweak Hooks**
  - For creative routes (A, B, and D-adaptation), delivers one copy-ready primary prompt plus two concise, one-line aesthetic tweak directions so users can explore different moods without wall-of-text clutter.
- **Multi-Model Translation (`references/models.md`)**
  - **Anima**: Tag order, Gelbooru/Danbooru tag verification, and natural-language spatial/lighting bindings.
  - **Krea 2**: Coherent natural-language framing, materials, and reserved text zones.
  - **MOSS-Image**: Caption mode and pixel-accurate Layout JSON compilation (`scripts/compile_moss_prompt.py`) supporting `summary.canvas` (`single` / `multi_panel` / `collage`), `palette`, `meta`, and `tags`.
  - **FLUX (Dev / Schnell)** & **SDXL**: Natural-language vs. `(word:weight)` / `BREAK` syntax boundaries and conditional negative prompting.
- **Tag Lookup & Museum Reference Workflow (`references/sources.md`, `references/aesthetic-cases.md`)**
  - Supports Gelbooru, Danbooru API, community `danbooru.csv` snapshot lookup, and public-domain museum collections (Library of Congress, Smithsonian, Art Institute of Chicago), with offline graceful degradation.

---

## Repository Structure

```text
comfyui-prompt-studio/
├── SKILL.md                          # Core skill instructions, 5 routes, and delivery format
├── agents/
│   └── openai.yaml                   # Agent interface metadata
├── references/
│   ├── art-direction.md              # 4 aesthetic dimensions, empty-word interception, examples
│   ├── aesthetic-cases.md            # Contrasting cases & public-domain museum references
│   ├── models.md                     # Syntax rules for Anima, Krea 2, MOSS-Image, FLUX, SDXL
│   ├── scenarios.md                  # Acceptance test scenarios
│   └── sources.md                    # Tag lookup workflow & reference repositories
├── scripts/
│   ├── compile_moss_prompt.py        # MOSS-Image Caption/Layout JSON compiler (UTF-8 safe)
│   └── LICENSE-OpenMOSS.txt          # Apache-2.0 license for the OpenMOSS compiler script
└── tests/
    └── test_compile_moss_prompt.py   # 11 unit tests for the MOSS-Image compiler
```

---

## Quick start

### 1. Install and try the skill

Run the project-local command in PowerShell from your project root:

```powershell
git clone --depth 1 https://github.com/missuxiao/comfyui-prompt-studio.git .agents/skills/comfyui-prompt-studio
```

For a user-wide install in Bash:

```bash
git clone --depth 1 https://github.com/missuxiao/comfyui-prompt-studio.git ~/.agents/skills/comfyui-prompt-studio
```

Run the project-local command from your project root with Git installed. You can also [download the current main branch ZIP](https://github.com/missuxiao/comfyui-prompt-studio/archive/refs/heads/main.zip). Rename the extracted top-level folder to `comfyui-prompt-studio` and move it under `.agents/skills/` so the folder directly contains `SKILL.md`. Source ZIPs in [Releases](https://github.com/missuxiao/comfyui-prompt-studio/releases/latest) correspond to their version tags.

Open a new Codex session in that project and send one of these requests. Codex writes the prompt in chat. Use your own ComfyUI workflow to render it.

- `Use comfyui-prompt-studio to turn “a lonely lighthouse in a storm” into a FLUX prompt.`
- `Use $comfyui-prompt-studio Route B to rewrite this Krea 2 anime prompt. Preserve the subject and scene: 1girl, solo, short hair, holding umbrella, clear umbrella, train platform, ocean in background, sunset, anime style, windy, quiet mood`
- `Use comfyui-prompt-studio Route C to polish “a red bicycle lean against a brick wall, centered composition, masterpiece”. Keep the composition and subject.`

### 2. Compile MOSS-Image Layout Drafts
For precise multi-element or text-layout prompts in MOSS-Image, validate and compile your UTF-8 Layout JSON draft:

```bash
python scripts/compile_moss_prompt.py draft.json
```

### 3. Run Unit Tests
Verify the MOSS-Image compiler (11 `unittest` cases, Python standard library only):

```bash
python -m unittest discover -s tests -v
```

---

## License

- This repository uses the [MIT License](LICENSE).
- The MOSS-Image compiler at `scripts/compile_moss_prompt.py` is derived from [OpenMOSS/MOSS-Image](https://github.com/OpenMOSS/MOSS-Image) and uses the [Apache-2.0 License](scripts/LICENSE-OpenMOSS.txt).
