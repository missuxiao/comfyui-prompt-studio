# ComfyUI Prompt Studio

**English** · [简体中文](README.zh-CN.md)

Turn an idea, an existing prompt, or a reference image into a prompt for your image model. You can also use the skill to diagnose a render. Copy the result into your own ComfyUI workflow.

## Anime example

| Before | After |
| --- | --- |
| ![Before](assets/krea2-anime-before.png) | ![After](assets/krea2-anime-after.png) |

Both prompts describe a short-haired character with a clear umbrella at a seaside station. The rewrite places her on the left, sends the tracks diagonally into the distance, and specifies warm rim light against blue-gray platform shadows.

Renders by Xiao. Both use the same ComfyUI workflow and Krea 2 Turbo FP8 with seed 100, 1088 × 1456, Euler / simple, 8 steps, and CFG 1.0. LoRA and prompt expansion were off for both renders.

### Before

```text
1girl, solo, short hair, holding umbrella, clear
umbrella, train platform, ocean in background,
sunset, anime style, windy, quiet mood
```

### After

```text
anime style, 1girl, solo, short hair blowing in the
sea breeze, holding a clear umbrella, wide shot of a
seaside train platform, girl standing on the left
third of the frame, railway tracks running
diagonally from the lower right toward the distant
end of the platform, open sea visible beyond the
tracks, low sunset behind the girl, thin amber light
along the edge of the umbrella and her windblown
hair, a faint glint on the rails, platform in soft
blue-gray shadow, quiet mood
```

## Photorealistic example

| Before | After |
| --- | --- |
| ![Before](assets/krea2-lighthouse-before.png) | ![After](assets/krea2-lighthouse-after.png) |

Both renders show an old coastal lighthouse after rain. In the rewrite, the tower sits to the right and wet rock ledges lead toward it. Pools reflect the sky. Both runs use Krea 2 Turbo FP8, seed 271828, 1024 × 1024, Euler / simple, 8 steps, and CFG 1.0, with LoRA and expansion off. Only the positive prompt changes.

### Before

```text
Photograph of an old lighthouse on a rocky coast
after rain. No people.
```

### After

```text
A wide, eye-level photograph of an old stone
lighthouse on a rocky coast just after rain. The
lighthouse stands on the right third, with a low
gray sea horizon and open sky to the left. A break
in the clouds lets soft side light graze the tower,
picking out the damp stone and worn paint around its
lantern room. Wet slate ledges run diagonally from
the lower left toward the tower, with small pools
reflecting the pale sky. Keep the coast empty of
people.
```

## What it does

- Draft a prompt from an idea, or rewrite the lighting and framing while keeping the subject and scene.
- Make targeted edits, describe a reference image, or diagnose a prompt or workflow issue.
- Adapt prompts for Anima, Krea 2, MOSS-Image, FLUX, and SDXL. See the [model guide](references/models.md).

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

## Repository Structure

```text
comfyui-prompt-studio/
├── .gitignore
├── assets/
│   ├── krea2-anime-before.png
│   ├── krea2-anime-after.png
│   ├── krea2-lighthouse-before.png
│   └── krea2-lighthouse-after.png
├── CHANGELOG.md
├── LICENSE
├── README.md
├── README.zh-CN.md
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

## License

- This repository uses the [MIT License](LICENSE).
- The MOSS-Image compiler at `scripts/compile_moss_prompt.py` is derived from [OpenMOSS/MOSS-Image](https://github.com/OpenMOSS/MOSS-Image) and uses the [Apache-2.0 License](scripts/LICENSE-OpenMOSS.txt).
