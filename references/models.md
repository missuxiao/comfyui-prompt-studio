# 模型写法

## Anima

读 [官方模型卡](https://huggingface.co/circlestone-labs/Anima) 的 Tag order 和 Natural language prompting tips。支持标签、自然语言及混合。同义标签两站冲突时，官方建议用 Gelbooru 拼写。标签适合标记服饰、动作、视角和媒介。两个主体的归属、具体空间关系和光区用自然语言补充。只有用户提供或确认存在时才使用 LoRA 触发词。按具体模型版本和工作流处理负面词，不预填固定画质词串。

## Krea 2

读 [官方提示词指南](https://github.com/krea-ai/krea-2/blob/main/docs/prompting.md) 并区分具体版本。默认写连贯的自然语言，让主体、环境、机位、主光和材料形成一幅自洽的画面。官方指南提到 Turbo 可从更丰富的描述获益。把长度用于画面中可见的具体关系和材质。封面可直接说明留字区、裁切和相对比例。

## MOSS-Image

遵循 [OpenMOSS 官方 Skill](https://github.com/OpenMOSS/MOSS-Image/blob/main/skills/moss-image-prompt-enhancer/SKILL.md)。自由构图用 Caption。标题位置、物件分区或多格画面需要精确控制时用 Layout。优先从用户工作流取得成图尺寸。只给比例时，可给一个明确标为建议的尺寸，并提醒使用该尺寸或在尺寸改变时重新编译。

Layout 草稿使用 UTF-8 JSON。`width` 和 `height` 为实际成图像素、均为正的 16 倍数。`bbox_coord_space` 为 `abs`，`bbox_format` 为 `xyxy`。`summary.caption` 写整幅画面。`items` 为扁平数组，每项有 `label`（`object`、`character` 或 `text`）、`caption`、`bbox`（像素坐标 `[左,上,右,下]`）。`text` 项必须有 `text` 字段，逐字保留，只以 JSON 的 `\n` 表达指定换行。

- `summary.canvas` 为可选字符串，只接受 `single`（单幅）、`multi_panel`（多格）和 `collage`（拼贴）。实际成图尺寸仍由 `width` 和 `height` 提供。
- `summary.palette` 写全图配色，如 `["navy", "warm ivory"]`。`summary.meta` 可写整体媒介或风格描述。两者均为可选字符串数组。
- `items[].palette` 写该项的局部配色，`items[].tags` 写该项的简短标签。两者均为可选字符串数组，适用于各类 `label`。上述数组可为空，填写时每项须为非空白字符串。

用 Agent 的 shell 执行 `python <skill目录>/scripts/compile_moss_prompt.py <草稿.json>`。粘贴编译结果。草稿与编译词分开，改尺寸或框后重新编译。脚本不可用时说明并交付可读草稿，可额外给 Caption 备用。框与文字是模型指令，出图字形和位置仍需核验。脚本来自 OpenMOSS/MOSS-Image 提交 `a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484` 中的 `skills/moss-image-prompt-enhancer/scripts/compile_prompt.py`，本地版本配置标准流为 UTF-8，并附 Apache-2.0 许可。

## Flux（含 FLUX.1 Dev / Schnell）

- 默认用连贯的自然语言写主体、空间关系、光线和材质。避免堆标签或默认加括号权重。实际加权语法由工作流的编码节点决定。
- 官方 FLUX.1 工作流优先用正向描述。使用 `BasicGuider` 或标准采样器 `CFG=1` 时，一般省略负面提示词。`FluxGuidance` 的模型引导值和采样器 `CFG` 是不同参数。自定义工作流以采样节点是否实际使用负面 conditioning 为准。
- 保留用户锁定的 LoRA 触发词、权重写法和工作流参数。其他版本按具体模型卡和节点核对。

参考 [ComfyUI FLUX.1 官方工作流](https://docs.comfy.org/tutorials/flux/flux-1-text-to-image)和 [ComfyUI 采样实现](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy/samplers.py)。

## SDXL（含衍生写实 / 二次元微调模型）

- 用自然语言交代主体关系和构图，可搭配简短标签补充服饰、视角或媒介。写实或二次元微调模型的标签偏好和专有触发词以对应模型卡为准。
- 确认使用支持加权的 ComfyUI 文本编码节点时，可用 `(词:权重)` 强调具体元素。`BREAK` 可在 AUTOMATIC1111 等明确支持该语法的解析器中另起一段 token。使用内置 `CLIPTextEncode` 或 `CLIPTextEncodeSDXL` 时，只有工作流另带兼容解析器才新增 `BREAK`。
- 确认采样器实际使用负面 conditioning 时，才另给针对具体问题的负面词。保留用户锁定的触发词、权重、分段写法和工作流参数。

参考 [Stability AI 模型卡](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0)、[ComfyUI 文本编码节点](https://docs.comfy.org/built-in-nodes/ClipTextEncode)和 [AUTOMATIC1111 的 BREAK 说明](https://github.com/AUTOMATIC1111/stable-diffusion-webui/wiki/Features#break-keyword)。

## 其他模型

有具体模型时先查官方模型卡或版本资料，按其明确支持的文本格式和控制项适配。没有可靠资料就输出通用自然语言，并标明待确认的语法或控制项。
