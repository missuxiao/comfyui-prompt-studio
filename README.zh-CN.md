# ComfyUI Prompt Studio

**把粗糙的想法，变成精准的 ComfyUI 提示词，出图更好看。**

这是一个在 Codex 或其他支持 `SKILL.md` 的助手里用的提示词 Skill。在对话里改好提示词，复制到自己的 ComfyUI 工作流出图即可。

[![Stars](https://img.shields.io/github/stars/missuxiao/comfyui-prompt-studio)](https://github.com/missuxiao/comfyui-prompt-studio/stargazers)
[![Release](https://img.shields.io/github/v/release/missuxiao/comfyui-prompt-studio)](https://github.com/missuxiao/comfyui-prompt-studio/releases/latest)
[![License](https://img.shields.io/github/license/missuxiao/comfyui-prompt-studio)](LICENSE)

[快速上手](#快速上手) · [示例](#示例) · [模型指南](references/models.md) · [更新日志](CHANGELOG.md)

[English](README.md) · **简体中文**

| 改写前 | 改写后 |
| --- | --- |
| ![改写前](assets/krea2-anime-before.png) | ![改写后](assets/krea2-anime-after.png) |

*同一个想法，Skill 改写之后。完整对比见[示例](#示例)。*

## 快速上手

如果只在当前 Codex 项目里用，在项目根目录运行下面的命令。

```sh
git clone --depth 1 https://github.com/missuxiao/comfyui-prompt-studio.git .agents/skills/comfyui-prompt-studio
```

在这个项目里打开新的 Codex 会话，贴上旧提示词，再加下面这句。

> 用 $comfyui-prompt-studio 把光线改成窗边柔光。保留原构图，LoRA 触发词、权重和其余原文都照旧。

例如，`霓虹侧光` 可以换成 `窗边柔光`，提示词的其他部分逐字照留。

如果想在 Bash 下装到用户目录，可把命令最后的路径换成 `~/.agents/skills/comfyui-prompt-studio`。也可以下载 [main 分支 ZIP](https://github.com/missuxiao/comfyui-prompt-studio/archive/refs/heads/main.zip) 或 [Release](https://github.com/missuxiao/comfyui-prompt-studio/releases/latest) 的源码包，把解压后的文件夹命名为 `comfyui-prompt-studio`，放到 `.agents/skills/` 下。打开这个文件夹应当直接看到 `SKILL.md`。其他助手的安装位置以它自己的文档为准。

## 示例

下面两组是重新构思构图和光影的例子。

### 动漫示例

| 改写前 | 改写后 |
| --- | --- |
| ![改写前](assets/krea2-anime-before.png) | ![改写后](assets/krea2-anime-after.png) |

两组提示词都保留短发角色、透明雨伞和海边车站。改写明确了左侧人物、向远处延伸的斜向铁轨，以及伞缘的暖色逆光和站台的蓝灰阴影。

示例由 Xiao 提供。两图均用同一 ComfyUI 工作流和 Krea 2 Turbo FP8，种子 100，1088 × 1456，Euler / simple，8 步，CFG 1.0。两组均关闭 LoRA 和提示词扩写。

#### 改写前

```text
1girl, solo, short hair, holding umbrella, clear
umbrella, train platform, ocean in background,
sunset, anime style, windy, quiet mood
```

#### 改写后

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

### 写实示例

| 改写前 | 改写后 |
| --- | --- |
| ![改写前](assets/krea2-lighthouse-before.png) | ![改写后](assets/krea2-lighthouse-after.png) |

两张图都是雨后的海边灯塔。改写后，灯塔移到右侧，前景湿岩把视线引向塔身，积水映出天空。两次生成只改正向提示词。模型为 Krea 2 Turbo FP8，种子 271828，1024 × 1024，Euler / simple，8 步，CFG 1.0，关闭 LoRA 和扩写。

#### 改写前

```text
Photograph of an old lighthouse on a rocky coast
after rain. No people.
```

#### 改写后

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

## 编译 MOSS-Image Layout 草稿
当需要精确控制文字排版、多格构图或区域配色时，使用编译器校验并生成 MOSS-Image 提示词：

```bash
python scripts/compile_moss_prompt.py draft.json
```

## 运行单元测试
仅依赖 Python 标准库 `unittest`，运行全部 11 项编译器测试：

```bash
python -m unittest discover -s tests -v
```

## 目录结构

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

## 许可

- 本仓库采用 [MIT 许可](LICENSE)。
- `scripts/compile_moss_prompt.py` 源自 [OpenMOSS/MOSS-Image](https://github.com/OpenMOSS/MOSS-Image)，采用 [Apache-2.0 许可](scripts/LICENSE-OpenMOSS.txt)。
