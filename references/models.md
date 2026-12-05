# 模型写法

## Anima

读 [官方模型卡](https://huggingface.co/circlestone-labs/Anima) 的 Tag order 和 Natural language prompting tips。支持标签、自然语言及混合。同义标签两站冲突时，官方建议用 Gelbooru 拼写。标签适合标记服饰、动作、视角和媒介。两个主体的归属、具体空间关系和光区用自然语言补充。只有用户提供或确认存在时才使用 LoRA 触发词。按具体模型版本和工作流处理负面词，不预填固定画质词串。

## Krea 2

读 [官方提示词指南](https://github.com/krea-ai/krea-2/blob/main/docs/prompting.md) 并区分具体版本。默认写连贯的自然语言，让主体、环境、机位、主光和材料形成一幅自洽的画面。官方指南提到 Turbo 可从更丰富的描述获益。把长度用于画面中可见的具体关系和材质。封面可直接说明留字区、裁切和相对比例。

## MOSS-Image

遵循 [OpenMOSS 官方 Skill](https://github.com/OpenMOSS/MOSS-Image/blob/main/skills/moss-image-prompt-enhancer/SKILL.md)。自由构图用 Caption。标题位置、物件分区或多格画面需要精确控制时用 Layout。优先从用户工作流取得成图尺寸。只给比例时，可给一个明确标为建议的尺寸，并提醒使用该尺寸或在尺寸改变时重新编译。

Layout 草稿使用 UTF-8 JSON。`width` 和 `height` 为实际成图像素、均为正的 16 倍数。`bbox_coord_space` 为 `abs`，`bbox_format` 为 `xyxy`。`summary.caption` 写整幅画面。`items` 为扁平数组，每项有 `label`（`object`、`character` 或 `text`）、`caption`、`bbox`（像素坐标 `[左,上,右,下]`）。`text` 项必须有 `text` 字段，逐字保留，只以 JSON 的 `\n` 表达指定换行。

用 Agent 的 shell 执行 `python <skill目录>/scripts/compile_moss_prompt.py <草稿.json>`。粘贴编译结果。草稿与编译词分开，改尺寸或框后重新编译。脚本不可用时说明并交付可读草稿，可额外给 Caption 备用。框与文字是模型指令，出图字形和位置仍需核验。脚本来自 OpenMOSS/MOSS-Image 提交 `a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484` 中的 `skills/moss-image-prompt-enhancer/scripts/compile_prompt.py`，原样附入并附 Apache-2.0 许可。

## 其他模型

有具体模型时先查官方模型卡或版本资料，按其明确支持的文本格式和控制项适配。没有可靠资料就输出通用自然语言，并标明待确认的语法或控制项。
