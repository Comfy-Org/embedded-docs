# Trellis2 上采样阶段

此节点将形状 latent 上采样为高分辨率稀疏坐标，并在目标分辨率下准备第二阶段形状采样的第二次采样过程。它会将各阶段的元数据附加到 conditioning 上，以便模型在生成过程中使用。

## 输入

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `正面` | 正向 conditioning，上采样阶段的形状元数据将附加到其上。 | CONDITIONING | 是 | |
| `负面` | 负向 conditioning，上采样阶段的形状元数据将附加到其上。 | CONDITIONING | 是 | |
| `shape_latent` | 来自第一阶段形状 KSampler 的形状 latent 输出。 | LATENT | 是 | |
| `vae` | 用于将形状 latent 解码为高分辨率稀疏坐标的 Trellis2 VAE。 | VAE | 是 | |
| `target_resolution` | 上采样后形状的体素分辨率。数值越高 = 细节越多，显存占用越大。默认值：1024。 | INT | 是 | 1024 - 2048 （步长：128） |

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `正面` | 附加了上采样阶段形状元数据的正向 conditioning。 | CONDITIONING |
| `负面` | 附加了上采样阶段形状元数据的负向 conditioning。 | CONDITIONING |
| `latent` | 为目标分辨率下第二阶段形状采样准备的零填充 latent，其中携带上采样后的坐标、每样本坐标数量以及坐标分辨率元数据。 | LATENT |

## 使用分辨率为 64 的形状潜变量

结构解码器提供分辨率为 32 或 64 的体素网格。`Trellis2ShapeStage` 使用该网格为第一轮形状采样做准备。`Trellis2UpsampleStage` 对第一轮采样器生成的形状潜变量应用四个上采样块：分辨率 32 对应 512 网格，分辨率 64 对应 1024 网格。该节点的坐标尺度固定为 512，在 1024 网格上可能导致坐标量化错误并损坏网格模型。512 和 1024 是中间稀疏坐标网格的大小，不是返回的潜变量网格大小。在 ComfyUI v0.43.1 中，返回的潜变量将坐标网格的标称分辨率记录为 `target_resolution // 16`（例如，1024 → 64）。

在分辨率为 64 的工作流中，绕过 `Trellis2UpsampleStage` 和第二轮形状采样。将第一阶段形状采样器的 LATENT 输出连接到 `VaeDecodeShapeTrellis.samples`，并将适用的 TRELLIS.2 VAE 连接到 `VaeDecodeShapeTrellis.vae`。跳过上采样可能改变输出。直接解码仍可能生成非常密集的网格；在执行高内存占用操作之前，请按需减少多边形数量。仅测试几何体无法验证纹理生成、UV 处理或 4K 烘焙是否成功。尚未证实坐标尺度不匹配是所报告的内存不足 (OOM) 的唯一原因。

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/zh.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
