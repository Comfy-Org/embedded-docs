# Trellis2 上采样阶段

此节点为按目标分辨率进行第二轮形状采样做准备。它根据第一轮采样得到的形状潜变量提高稀疏坐标网格的分辨率，并将该阶段的元数据添加到条件中。

## 输入

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `正面` | 正向条件（`positive`），用于接收上采样阶段的形状元数据。 | CONDITIONING | 是 | |
| `负面` | 负向条件（`negative`），用于接收上采样阶段的形状元数据。 | CONDITIONING | 是 | |
| `shape_latent` | 形状阶段第一个 `KSampler` 的 LATENT 输出。 | LATENT | 是 | |
| `vae` | 用于将形状潜变量解码为稀疏坐标的 TRELLIS.2 形状 VAE。 | VAE | 是 | |
| `target_resolution` | 上采样后形状的体素分辨率。较高的值有助于呈现更多细节，但也会占用更多显存。默认值为 1024。 | INT | 是 | 1024 - 2048 （步长：128） |

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `正面` | 已附加上采样阶段形状元数据的正向条件（`positive`）。 | CONDITIONING |
| `负面` | 已附加上采样阶段形状元数据的负向条件（`negative`）。 | CONDITIONING |
| `latent` | 为第二轮形状采样准备的零初始化潜变量，包含量化后的坐标、每个样本的坐标数量和网格的标称分辨率。 | LATENT |

## 结构分辨率为 64 时的变通方法

`VaeDecodeStructureTrellis2` 生成分辨率为 32 或 64 的体素网格。`Trellis2ShapeStage` 使用该网格准备第一轮形状采样。`Trellis2UpsampleStage` 对采样得到的形状潜变量应用四个上采样块。每个块都将分辨率翻倍，因此中间稀疏坐标网格的分辨率从 32 提高到 512，或从 64 提高到 1024。

在 ComfyUI v0.43.1 中，该节点量化坐标时将输入坐标尺度固定为 512。对于分辨率为 1024 的网格，这可能导致坐标超出预期范围，进而损坏网格模型。返回的潜变量中记录的网格标称分辨率为 `target_resolution // 16`（目标分辨率为 1024 时，该值为 64）。

1. 跳过 `Trellis2UpsampleStage` 和第二轮形状采样。
2. 将形状阶段第一个 `KSampler` 的 LATENT 输出直接连接到 `VaeDecodeShapeTrellis.samples`。
3. 将同一个 TRELLIS.2 形状 VAE 同时连接到 `VaeDecodeStructureTrellis2.vae` 和 `VaeDecodeShapeTrellis.vae`。

跳过上采样可能会改变结果。直接解码仍可能生成非常密集的网格。执行占用大量内存的操作前，请根据需要减少网格的多边形数量。

本次测试仅涵盖几何体生成。纹理生成、UV 处理和 4K 烘焙均未测试，执行这些操作时仍可能出现内存不足。尚未证实坐标尺度不匹配是所报告的内存不足（OOM）错误的唯一原因。

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/zh.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
