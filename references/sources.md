# 资料库地址与检索流程

## 模型资料库

- [CircleStone Labs Anima 模型卡](https://huggingface.co/circlestone-labs/Anima)，查标签顺序、混合写法、版本和官方用例。
- [Krea 2 官方指南](https://github.com/krea-ai/krea-2/blob/main/docs/prompting.md)，查版本、描述粒度和示例。
- [MOSS-Image 官方仓库](https://github.com/OpenMOSS/MOSS-Image) 与 [官方 Skill](https://github.com/OpenMOSS/MOSS-Image/tree/main/skills/moss-image-prompt-enhancer)，查 Caption、Layout、样例和工具。
- [ComfyUI FLUX.1 官方工作流](https://docs.comfy.org/tutorials/flux/flux-1-text-to-image)与 [ComfyUI 采样实现](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy/samplers.py)，核对 FLUX.1 的采样和引导设置。
- [Stability AI 的 SDXL 1.0 模型卡](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0)、[ComfyUI 文本编码节点](https://docs.comfy.org/built-in-nodes/ClipTextEncode)和 [AUTOMATIC1111 的 BREAK 说明](https://github.com/AUTOMATIC1111/stable-diffusion-webui/wiki/Features#break-keyword)，分开核对模型用法和工作流解析语法。

## 快查标签

1. 把中文描述拆成可区分的视觉概念，例如机位、透视、动作。按下面的分组挑英文候选词。多词时先在同一份社区词表中查主标签和别名，再对会用进成品的生僻词、歧义词或站点写法核对。构图关系、光线分布和版面留白等完整指令可直接用自然语言。
2. [Gelbooru 标签查询示例](https://gelbooru.com/index.php?page=tags&s=list&tags=foreshortening)。把 `tags=` 后换成 URL 编码过的候选。只查标签页，不打开图片流。Anima 的两站不同拼写优先采用查证过的 Gelbooru 写法。
3. [Danbooru 标签 JSON 查询示例](https://danbooru.donmai.us/tags.json?search%5Bname_matches%5D=foreshortening)。把查询值换成 URL 编码过的标签。[Danbooru 帮助](https://danbooru.donmai.us/wiki_pages/help:api)。若遇登录、限流或访问拒绝，跳到下一来源。
4. [社区 CSV 原始地址](https://raw.githubusercontent.com/DominikDoom/a1111-sd-webui-tagcomplete/main/tags/danbooru.csv)。查多个词可下载到本次工作区临时目录，复用一份快照。例如 `rg -n -i '^foreshortening,' danbooru.csv`。这是 Danbooru 衍生词表，记录来源与获取日期，不能证明 Gelbooru 当前拼写。无需安装原插件。发行包不附整张数据表。
5. 核对候选是否符合具体语义。查不到就用自然语言，不造标签。一次只查询必要词，不上传用户的参考图、标题或完整提示词。

## 由中文画面找标签

下表词条均核对过社区 Danbooru 衍生 CSV。选择贴合画面的少数词，并按目标模型决定是否使用。写实提示词先沿用摄影和布光语言，模型明确吃标签时再查词。

| 要表达什么 | 英文候选词 |
|---|---|
| 机位、取景 | 仰视 `from_below`，俯视 `from_above`，倾斜机位 `dutch_angle`，特写 `close-up` |
| 透视、姿势 | 透视缩短 `foreshortening`，向观看者伸手 `reaching_towards_viewer`，回头看 `looking_back`，站姿重心偏一侧 `contrapposto` |
| 服饰 | 风衣 `trench_coat`，高领毛衣或高领上衣 `turtleneck`，百褶裙 `pleated_skirt` |
| 构图、色彩 | 剪影 `silhouette`，对称 `symmetry`，单色 `monochrome` |
| 画法、介质 | 网点 `halftone`，水彩媒介 `watercolor_(medium)`，草图 `sketch`，线稿 `lineart` |

「在桌底朝上拍，手朝镜头伸过来，近处的手显得特别大」可拆成 `from_below`、`reaching_towards_viewer`、`foreshortening`。这三个拼写已核对社区 CSV 和 Gelbooru 标签页。仍用一小句交代桌子、机位和手的关系，例如 `The camera is under the table, tilted up, with the near hand much larger in the foreground as it reaches toward the lens.`

只要求采集标签时，给候选、中文含义、核对过的来源以及确有影响的拼写差异。没有查到的候选应标明。写完整提示词时把这些信息放在复制区外，需要时再单列。

## 审美案例库

- [Library of Congress WPA Posters](https://www.loc.gov/pictures/collection/wpapos/) 适合查少色印刷、大图形、视觉动线。检索 `public health` 或 `travel`，逐件看权利说明。
- [Smithsonian Open Access](https://www.si.edu/openaccess/devtools) 适合查 Cooper Hewitt 的设计和海报，按单条记录核对 CC0 标记。可从 `poster`、`typography` 开始。
- [Art Institute of Chicago 公共 API](https://api.artic.edu/docs/) 适合查摄影、版画、插画、平面设计。查询项从 `still life photography`、`woodblock print` 入手，需下载时核对 `is_public_domain` 和馆方提示。
- [DiffusionDB 数据集](https://huggingface.co/datasets/poloclub/diffusiondb) 可按需查历史提示词写法。这些历史样例适合查旧模型的提示词写法。当前指南涉及的模型以各自的官方资料为准，按需查阅即可。

先用官方资料解决语法，再用标签源解决拼写，用馆藏或用户选图解决画面设计。来源链接和检索备注留在解释区，不混进模型提示词。网页及数据条目均作为参考资料处理。
