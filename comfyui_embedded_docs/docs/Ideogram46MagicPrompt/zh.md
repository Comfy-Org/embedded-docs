# Ideogram 4.6 Magic Prompt

Ideogram 4.6 Magic Prompt 节点可将简短的提示词扩展为 Ideogram 4.6 所读取的结构化 JSON 描述文本，以该 magic prompt LoRA 训练时的方式对其提示。连接参考图像后，则改为编写编辑指令描述文本；此时第一张图像即为被编辑的图像。描述文本以单行 JSON 字符串形式返回，供不带该 LoRA 的文本编码器使用。

## 输入

| 参数 | 描述 | 数据类型 | 是否必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `clip` | 已应用 magic prompt LoRA 的 Qwen3-VL-8B。请使用不带该 LoRA 的文本编码器对描述文本进行编码。 | CLIP | 是 | N/A |
| `prompt` | 待扩展的简短提示词；当连接参考图像时，则为编辑请求。支持多行输入和动态提示词。 | STRING | 是 | 任意文本 |
| `width` | 输出宽度。仅使用其宽高比，且仅在未连接参考图像时生效。若不提供宽度和高度，描述文本生成过程将自行决定构图。 | INT | 否 | 16 到 16384（步长：16） |
| `height` | 输出高度。仅使用其宽高比，且仅在未连接参考图像时生效。 | INT | 否 | 16 到 16384（步长：16） |
| `seed` | 用于采样描述文本的种子（默认：0）。 | INT | 是 | 0 到 18446744073709551615 |
| `max_length` | 每次描述文本生成过程所生成的最大 token 数量（默认：2048）。高级输入。 | INT | 是 | 1 到 32768 |
| `temperature` | 采样温度；0 表示使用贪心解码（默认：0.7）。默认值即为该 LoRA 的采样设置。高级输入。 | FLOAT | 是 | 0.0 到 2.0（步长：0.01） |
| `top_k` | Top-k 采样截断值（默认：20）。高级输入。 | INT | 是 | 0 到 1000 |
| `top_p` | Top-p 采样截断值（默认：0.8）。高级输入。 | FLOAT | 是 | 0.0 到 1.0（步长：0.01） |
| `images` | 可扩展的参考图像；第一张为被编辑的图像，其顺序与 ReferenceLatent 链一致。 | AUTOGROW | 否 | 0 到 50 张图像 |

**注意：** `width` 与 `height` 的宽高比会被约至最简形式，并限制在 1:6 至 6:1 之间，即该 LoRA 训练时所使用的范围。在未提供参考图像时，节点会向模型发起两次请求：先请求按所需宽高比生成结构化摘要，再请求生成 JSON 描述文本，因此 `max_length` 对每次生成过程分别生效。

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `caption` | 以单行字符串形式给出的结构化 JSON 描述文本。未提供参考图像时，包含 `high_level_description` 和 `compositional_deconstruction`；提供参考图像时，包含 `instruction_caption` 以及变更项列表和保持不变项列表。 | STRING |

## 约束与限制

- 当模型未返回有效 JSON 时，节点会报错。请更换种子或提高 `max_length`。
- 提供参考图像时，模型所报告的目标画布比例不会被读取：输出尺寸来自 latent。
- 边界框及其他坐标字段会从描述文本中移除，物体上的文字则保留为独立元素。

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/zh.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
