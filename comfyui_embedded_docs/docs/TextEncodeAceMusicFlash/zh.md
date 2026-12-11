# ACE Music Flash Generate Music

将描述文本和歌词转换为 ACE Music v1 Flash 模型的音频条件，从文本生成音乐 token，并报告这些 token 覆盖多少秒音频。该条件与返回的长度共同用于采样路径：将 `seconds` 连接到 Empty ACE Music Flash Latent Audio，使空 latent 与生成的音乐相匹配。

## 输入

选择 `plan_mode` 可决定编排计划是由此处的模型编写，还是取自你提供的文本。

### 通用输入

| 参数名 | 描述 | 数据类型 | 必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML 计划的生成方式：`generate` 要求语言模型编写计划，`use supplied plan` 则改用你编写或连接的计划。 | DYNAMIC_COMBO | 否 | `"generate"`<br>`"use supplied plan"` |
| `clip` | 用于对描述文本、歌词和乐谱进行分词、并对所生成的音乐 token 进行编码的 ACE Music Flash CLIP 模型。 | CLIP | 是 | N/A |
| `caption` | 要生成的音乐的描述，例如曲风、情绪、乐器和速度。支持多行输入和动态提示词。 | STRING | 是 | 任意文本 |
| `lyrics` | 要演唱的歌词。支持多行输入和动态提示词。 | STRING | 是 | 任意文本 |
| `duration` | 最长时长（秒）。歌曲可以提前结束（默认：30）。 | FLOAT | 是 | 0.08 到 600（步长：0.04） |
| `seed` | 控制生成的随机种子（默认：0）。 | INT | 是 | 0 到 18446744073709551615 |
| `use_abc` | 若 ABC 输入为空，则在此生成乐谱（默认：False）。高级设置。 | BOOLEAN | 是 | True<br>False |
| `abc` | 连接 Generate ABC、粘贴乐谱，或留空以生成没有乐谱的音乐（默认：空）。 | STRING | 否 | 多行文本 |
| `music_temperature` | 音乐阶段的采样温度。较低的值会得到更可预测的音乐（默认：1.0）。可选高级设置。 | FLOAT | 否 | 0.05 到 2.0（步长：0.05） |
| `music_top_k` | 音乐阶段保留的概率最高的 token 数量（默认：100）。可选高级设置。 | INT | 否 | 1 到 1000 |
| `music_top_p` | 音乐阶段的 nucleus 采样概率（默认：0.95）。可选高级设置。 | FLOAT | 否 | 0.01 到 1.0（步长：0.01） |
| `music_repetition_penalty` | 音乐阶段应用的重复惩罚（默认：1.2）。可选高级设置。 | FLOAT | 否 | 1.0 到 2.0（步长：0.005） |
| `music_penalty_window` | 音乐阶段中检查重复的最近 token 数量（默认：50）。设为零则禁用惩罚。可选高级设置。 | INT | 否 | 0 到 100 |
| `abc_temperature` | 乐谱阶段的采样温度，在本地生成乐谱时使用（默认：0.7）。可选高级设置。 | FLOAT | 否 | 0.05 到 2.0（步长：0.05） |
| `abc_top_k` | 乐谱阶段保留的概率最高的 token 数量（默认：30）。可选高级设置。 | INT | 否 | 1 到 1000 |
| `abc_top_p` | 乐谱阶段的 nucleus 采样概率（默认：0.9）。可选高级设置。 | FLOAT | 否 | 0.01 到 1.0（步长：0.01） |
| `abc_repetition_penalty` | 乐谱阶段应用的重复惩罚（默认：1.005）。可选高级设置。 | FLOAT | 否 | 1.0 到 2.0（步长：0.005） |
| `abc_penalty_window` | 乐谱阶段中检查重复的最近 token 数量（默认：100）。设为零则禁用惩罚。可选高级设置。 | INT | 否 | 0 到 100 |
| `loop_depth` | 每个生成的 token 经过语言模型共享层的次数（默认：2）。可选高级设置。 | INT | 否 | 1 到 20 |

### 生成计划输入

当 `plan_mode` 设为 `generate` 时会出现这些输入。

| 参数名 | 描述 | 数据类型 | 必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | 计划阶段的采样温度（默认：1.0）。 | FLOAT | 否 | 0.05 到 2.0（步长：0.05） |
| `plan_top_k` | 计划阶段保留的概率最高的 token 数量（默认：30）。 | INT | 否 | 1 到 1000 |
| `plan_top_p` | 计划阶段的 nucleus 采样概率（默认：0.9）。 | FLOAT | 否 | 0.01 到 1.0（步长：0.01） |
| `plan_repetition_penalty` | 计划阶段应用的重复惩罚（默认：1.0）。 | FLOAT | 否 | 1.0 到 2.0（步长：0.005） |
| `plan_penalty_window` | 计划阶段中检查重复的最近 token 数量（默认：0）。设为零则禁用惩罚。 | INT | 否 | 0 到 100 |

### 使用提供的计划输入

当 `plan_mode` 设为 `use supplied plan` 时会出现这些输入。

| 参数名 | 描述 | 数据类型 | 必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `plan` | 要使用的 YAML 计划。编写计划、连接 ACE Music Flash Generate ABC 的 `plan` 输出，或留空（默认：空）。 | STRING | 否 | 多行文本 |

## 输出

| 输出名 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `CONDITIONING` | 保存为模型生成的音乐 token 的音频条件。 | CONDITIONING |
| `seconds` | 生成音乐的时长（秒），由生成的音频 code 数量计算得出。 | FLOAT |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/zh.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
