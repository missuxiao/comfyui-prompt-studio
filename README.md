# ComfyUI Prompt Studio

**Turn rough ideas into precise ComfyUI prompts — and better renders.**

ComfyUI Prompt Studio is a prompt-writing skill for Codex and other assistants that support `SKILL.md`. Work on the prompt in chat, then paste it into your own ComfyUI workflow to render.

[![Stars](https://img.shields.io/github/stars/missuxiao/comfyui-prompt-studio)](https://github.com/missuxiao/comfyui-prompt-studio/stargazers)
[![Release](https://img.shields.io/github/v/release/missuxiao/comfyui-prompt-studio)](https://github.com/missuxiao/comfyui-prompt-studio/releases/latest)
[![License](https://img.shields.io/github/license/missuxiao/comfyui-prompt-studio)](LICENSE)

[Quick start](#quick-start) · [Examples](#examples) · [Model guide](references/models.md) · [Changelog](CHANGELOG.md)

**English** · [简体中文](README.zh-CN.md)

| Before | After |
| --- | --- |
| ![Before](assets/krea2-anime-before.png) | ![After](assets/krea2-anime-after.png) |

*Same idea, rewritten by the skill. See the full comparison in [Examples](#examples).*

## Quick start

To install the skill for one Codex project, run the command below from the project root.

```sh
git clone --depth 1 https://github.com/missuxiao/comfyui-prompt-studio.git .agents/skills/comfyui-prompt-studio
```

Open a new Codex session in that project, paste your existing prompt, and add the request below.

> Use $comfyui-prompt-studio to change the light to soft window light. Keep the composition, LoRA trigger words, weights, and the rest of the prompt exactly as written.

For example, `neon side light` can become `soft window light` while the rest of the prompt stays verbatim.

For a user-wide install in Bash, replace the last path in the command with `~/.agents/skills/comfyui-prompt-studio`. You can also download the [main branch ZIP](https://github.com/missuxiao/comfyui-prompt-studio/archive/refs/heads/main.zip) or a [release archive](https://github.com/missuxiao/comfyui-prompt-studio/releases/latest). Name the extracted folder `comfyui-prompt-studio` and move it under `.agents/skills/` so it contains `SKILL.md` directly. For other assistants, check their documentation for the skill directory.

## Examples

Both examples below show a rewrite that adjusts the framing and lighting.

### Anime example

| Before | After |
| --- | --- |
| ![Before](assets/krea2-anime-before.png) | ![After](assets/krea2-anime-after.png) |

Both prompts describe a short-haired character with a clear umbrella at a seaside station. The rewrite places her on the left, sends the tracks diagonally into the distance, and specifies warm rim light against blue-gray platform shadows.

Renders by Xiao. Both use the same ComfyUI workflow and Krea 2 Turbo FP8 with seed 100, 1088 × 1456, Euler / simple, 8 steps, and CFG 1.0. LoRA and prompt expansion were off for both renders.

#### Before

```text
1girl, solo, short hair, holding umbrella, clear
umbrella, train platform, ocean in background,
sunset, anime style, windy, quiet mood
```

#### After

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

### Photorealistic example

| Before | After |
| --- | --- |
| ![Before](assets/krea2-lighthouse-before.png) | ![After](assets/krea2-lighthouse-after.png) |

Both renders show an old coastal lighthouse after rain. In the rewrite, the tower sits to the right and wet rock ledges lead toward it. Pools reflect the sky. Both runs use Krea 2 Turbo FP8, seed 271828, 1024 × 1024, Euler / simple, 8 steps, and CFG 1.0, with LoRA and expansion off. Only the positive prompt changes.

#### Before

```text
Photograph of an old lighthouse on a rocky coast
after rain. No people.
```

#### After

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

## Compile MOSS-Image Layout Drafts
For precise multi-element or text-layout prompts in MOSS-Image, validate and compile your UTF-8 Layout JSON draft:

```bash
python scripts/compile_moss_prompt.py draft.json
```

## Run Unit Tests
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
