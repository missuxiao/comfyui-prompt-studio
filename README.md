# ComfyUI Prompt Studio

[中文文档](README.zh-CN.md) | [Changelog](CHANGELOG.md)

**ComfyUI Prompt Studio** is an agent skill that turns rough ideas, existing prompts, reference images, or failed renders into ready-to-use, art-directed prompts for ComfyUI and modern image generation models.

It decouples **visual art direction** from **model-specific syntax**, allowing one creative concept to be compiled cleanly for **Anima**, **Krea 2**, **MOSS-Image**, **FLUX**, **SDXL**, and other models—without requiring external ComfyUI nodes, generation APIs, or prompt-rewriting services.

---

## Before and after · Krea 2 creative rewrite

Ask the agent to use `comfyui-prompt-studio` (Route B) to make the following Krea 2 prompt more visually specific.

| Before | After |
| --- | --- |
| ![Before rewrite, Krea 2 render](assets/krea2-before.png) | ![After rewrite, Krea 2 render](assets/krea2-after.png) |

Rendered in ComfyUI 0.42.5 with the Krea 2 Turbo text-to-image template's sampling settings. The API graph sends the prompt straight to the Krea 2 text encoder, with prompt expansion and LoRA disabled. Both runs use `krea2/krea2_turbo_fp8.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors`, and `qwen_image_vae.safetensors`. Settings are Euler / simple, 8 steps, CFG 1.0, denoise 1.0, 1024 × 1024, seed 42, and zeroed negative conditioning. Only the positive prompt changes.

### Before

```text
a girl in a cafe, rainy day, warm light, masterpiece, best quality, 8k, ultra detailed, cinematic lighting, photorealistic
```

### After

```text
A candid medium shot of a young woman seated at a small corner table beside a rain-streaked cafe window, seen slightly off-center with the wet glass and empty street filling the left third. Cool overcast daylight from the rain-soaked street washes across her profile, her dark wool coat, and the condensation on the glass, while a single low-wattage tungsten pendant lamp deep behind the counter catches only the rim of her ceramic cup and a warm reflection on the wet tabletop. Shot on 35mm film with subtle shadow grain, slight halation around the warm interior bulb, and natural fabric creases; keep the rest of the cafe receding into muted slate and warm umber shadows.
```

- Cool window light defines the face, while a tungsten lamp adds warm highlights to the cup and table.
- The window and empty street occupy the left third, leaving the subject off-center.
- Film grain, halation, and fabric creases give the model concrete texture cues.

Reply with **1** to dim the lamp and push the palette toward cool slate, or **2** to frame the scene from behind a doorway and bring the table reflections forward.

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
git clone https://github.com/missuxiao/comfyui-prompt-studio.git .agents/skills/comfyui-prompt-studio
```

For a user-wide install in Bash:

```bash
git clone https://github.com/missuxiao/comfyui-prompt-studio.git ~/.agents/skills/comfyui-prompt-studio
```

You can also extract a [v1.0 source archive](https://github.com/missuxiao/comfyui-prompt-studio/releases/tag/v1.0) to either location. Keep `SKILL.md` directly inside the `comfyui-prompt-studio` directory.

Try sending one of these requests to your agent.

- `Use comfyui-prompt-studio to turn “a lonely lighthouse in a storm” into a FLUX prompt.`
- `Use comfyui-prompt-studio Route B for Krea 2 to rewrite “a girl in a cafe, rainy day, warm light, 8k, masterpiece”.`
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
