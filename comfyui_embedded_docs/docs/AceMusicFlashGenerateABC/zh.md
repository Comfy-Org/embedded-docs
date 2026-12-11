# ACE Music Flash Generate ABC

根据描述和歌词创建 ABC 记谱法的歌曲乐谱，以及描述编曲的 YAML 计划。乐谱和计划均以可编辑文本的形式返回，因此你可以在进行任何渲染之前阅读、修正或重写它们，并且两者都可以连接到 ACE Music Flash Generate Music 节点。除非你自行提供计划，否则由 ACE Music v1 Flash 语言模型编写这两者；在这种情况下，仅生成乐谱。

## 输入

选择 `plan_mode` 可决定计划是由此处的模型编写，还是取自你提供的文本。

### 通用输入

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML 计划的生成方式：`generate` 要求语言模型编写计划，`use supplied plan` 则采用你编写或连接的计划。 | DYNAMIC_COMBO | 否 | `"generate"`<br>`"use supplied plan"` |
| `clip` | 用于对描述和歌词进行分词，并解码生成的乐谱和计划的 ACE Music Flash CLIP 模型。 | CLIP | 是 | N/A |
| `caption` | 要创作的音乐的描述，例如流派、情绪、乐器和速度。支持多行输入和动态提示。 | STRING | 是 | 任意文本 |
| `lyrics` | 要谱曲的歌词。支持多行输入和动态提示。 | STRING | 是 | 任意文本 |
| `duration` | 歌曲长度，单位为秒（默认：30）。 | FLOAT | 是 | 0.08 到 600（步长：0.04） |
| `seed` | 控制生成的随机种子（默认：0）。 | INT | 是 | 0 到 18446744073709551615 |
| `max_abc_tokens` | 生成的 ABC 乐谱中的最大 token 数量（默认：8192）。高级设置。 | INT | 是 | 1 到 8192 |
| `abc_temperature` | 乐谱阶段的采样温度。较低的值会使乐谱更可预测（默认：0.7）。可选高级设置。 | FLOAT | 否 | 0.05 到 2.0（步长：0.05） |
| `abc_top_k` | 乐谱阶段保留的最高概率 token 数量（默认：30）。可选高级设置。 | INT | 否 | 1 到 1000 |
| `abc_top_p` | 乐谱阶段的核采样概率（默认：0.9）。可选高级设置。 | FLOAT | 否 | 0.01 到 1.0（步长：0.01） |
| `abc_repetition_penalty` | 乐谱阶段应用的重复惩罚（默认：1.005）。可选高级设置。 | FLOAT | 否 | 1.0 到 2.0（步长：0.005） |
| `abc_penalty_window` | 乐谱阶段检查重复的最近 token 数量（默认：100）。设为 0 可禁用该惩罚。可选高级设置。 | INT | 否 | 0 到 100 |
| `loop_depth` | 每个生成的 token 经过语言模型共享层的次数（默认：2）。可选高级设置。 | INT | 否 | 1 到 20 |

### 生成计划输入

当 `plan_mode` 设置为 `generate` 时，这些输入会出现。

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | 计划阶段的采样温度（默认：1.0）。 | FLOAT | 否 | 0.05 到 2.0（步长：0.05） |
| `plan_top_k` | 计划阶段保留的最高概率 token 数量（默认：30）。 | INT | 否 | 1 到 1000 |
| `plan_top_p` | 计划阶段的核采样概率（默认：0.9）。 | FLOAT | 否 | 0.01 到 1.0（步长：0.01） |
| `plan_repetition_penalty` | 计划阶段应用的重复惩罚（默认：1.0）。 | FLOAT | 否 | 1.0 到 2.0（步长：0.005） |
| `plan_penalty_window` | 计划阶段检查重复的最近 token 数量（默认：0）。设为 0 可禁用该惩罚。 | INT | 否 | 0 到 100 |

### 使用提供的计划输入

当 `plan_mode` 设置为 `use supplied plan` 时，这些输入会出现。

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `plan` | 要使用的 YAML 计划。请以块式 YAML 编写，因为一旦加入 `duration:` 行，单行流式映射就会失败；或者连接另一个 ACE Music Flash Generate ABC 节点的 `plan` 输出，因为连接此节点自身的输出会造成依赖循环。留空则由模型编写计划。`duration` 输入会替换计划中的任何 `duration:` 行（默认：空）。 | STRING | 否 | 多行文本 |

## 输出

| 输出名 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `abc` | 以 ABC 记谱法生成的乐谱。可以编辑它，或将其连接到 ACE Music Flash Generate Music 的 `abc` 输入。 | STRING |
| `plan` | 用于歌曲的计划，其 `duration:` 行设置为此节点的 `duration`。在 `generate` 模式下，或提供的计划为空时，由语言模型编写；否则即为你提供的计划。 | STRING |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/zh.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
