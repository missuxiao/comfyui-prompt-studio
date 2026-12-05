# Changelog

All notable changes to **ComfyUI Prompt Studio** are documented in this file.

## [v1.0] - 2026-12-06

Compared with `v0.1`, `v1.0` upgrades the skill from a basic prompt-polishing baseline to a structured aesthetic-direction and multi-model prompt studio, adding strict route isolation, a 4-dimensional visual framework, expanded ComfyUI model coverage, Windows UTF-8 compiler compatibility, and automated tests.

### Added
- **5-Route Intent Isolation (`SKILL.md`)**: Split user entry points into 5 non-overlapping routes:
  - **A. New Idea Generation**: Generates from a rough idea with 1 primary prompt + 2 one-line aesthetic tweak hooks.
  - **B. Creative Rewrite**: Rebuilds lighting, color, composition, and texture while preserving locked subjects/items (+ 2 tweak hooks).
  - **C. Conservative Polish**: Strictly locks original composition, subject, style, and unauthorized segments; only fixes grammar, removes unlocked empty buzzwords, or applies requested local edits (no hooks unless a variant is explicitly requested).
  - **D. Reference Reverse-Engineering & Adaptation**: Separates factual reverse-engineering (no hooks) from multi-image creative adaptation (`Observation -> Transferable Decision -> Limits`, + 2 tweak hooks).
  - **E. Failure Diagnosis**: Separates prompt conflicts from workflow/sampling/reference-weight issues, delivering a single verifiable change and fixed-seed comparison method.
- **4-Dimensional Aesthetic Kernel (`references/art-direction.md`)**:
  - Added actionable guidance and "templated vs. high-tension" comparisons across **Color Relationships**, **Lighting & Mood**, **Compositional Tension** (when to follow vs. break grids), and **Media & Texture** (physical imperfections over generic quality tags).
  - Added **Empty-Word Interception** (replacing unlocked `masterpiece`, `best quality`, `ultra detailed`, `8k`, `photorealistic`, `cinematic lighting`, `aesthetic` with visible physical decisions) and clear criteria for choosing conservative polish vs. bold rewrite.
  - Added tag-translation guidance linking media texture descriptions to `references/sources.md` for tag/hybrid models such as Anima.
- **Expanded Model Coverage (`references/models.md`)**:
  - Added **Flux** (`FLUX.1 Dev / Schnell`) guidance: natural language, `BasicGuider` / `CFG=1` negative-prompt omission, and `FluxGuidance` vs. sampler `CFG`.
  - Added **SDXL** (realistic & anime fine-tunes) guidance: `(word:weight)` syntax, `BREAK` parser compatibility, and conditional negative prompts.
  - Documented **MOSS-Image** Layout optional fields supported by the compiler: `summary.canvas` (`single` / `multi_panel` / `collage`), `summary.palette`, `summary.meta`, `items[].palette`, and `items[].tags`.
- **Automated Unit Tests (`tests/test_compile_moss_prompt.py`)**:
  - Added 11 `unittest` cases covering Caption mode, Layout coordinate centering, optional fields, multi-line `text` (`\n`), invalid dimensions/boxes, invalid JSON handling, input non-overwrite safety, replacement streams, and GBK/UTF-8 console encoding.

### Changed
- **Delivery Mechanism (`SKILL.md`)**: Replaced single-direction-only output in creative routes with **"1 Primary Prompt + 2 One-Line Aesthetic Tweak Hooks"** (pointing to specific aesthetic dimensions and expected visual changes without bloating the response).
- **MOSS Compiler (`scripts/compile_moss_prompt.py`)**: Configured `sys.stdout` and `sys.stderr` defensively to `utf-8` in `main()` so non-ASCII (e.g., Chinese) prompts compile cleanly on Windows non-UTF-8 consoles (GBK/cp936) without `UnicodeEncodeError`.

## [v0.1] - Initial Baseline

- Initial release of `comfyui-prompt-studio` combining image-to-prompt reverse-engineering and prompt optimization.
- Included core `SKILL.md` (17-line baseline), 5 reference docs (`art-direction.md`, `aesthetic-cases.md`, `models.md`, `scenarios.md`, `sources.md`), and `scripts/compile_moss_prompt.py` for Anima, Krea 2, and MOSS-Image.
