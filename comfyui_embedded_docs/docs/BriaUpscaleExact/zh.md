# Bria Upscale Exact

使用 Bria Upscale Exact 将图像最高放大 4 倍，它保留原始细节，而不是凭空生成新的纹理。可接受最高 16.8 百万像素的输入，结果最高可达 70 百万像素。

## 输入

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `image` | 要放大的图像。每次运行必须恰好一张图像；不接受批次。 | IMAGE | 是 | 单张图像 |
| `upscale_factor` | 图像宽度和高度各自乘以的倍数。输出限制为 70 百万像素。（默认：2.0） | FLOAT | 是 | 1.0 到 4.0（步长：0.1） |
| `seed` | 种子控制模型添加的精细细节；相同的种子、图像和设置会产生相同的结果。（默认：42） | INT | 是 | 1 到 4294967295 |
| `auto_downscale` | 当输出会超过 70 百万像素时降低倍数，并先对超过 16.8 百万像素的图像进行缩小。（默认：False） | BOOLEAN | 是 | True<br>False |
| `moderation` | 审核设置。将其设为 `"true"` 会显示 `visual_input_moderation` 和 `visual_output_moderation`，两者默认均关闭。 | DYNAMIC_COMBO | 是 | `"false"`<br>`"true"` |

当 `moderation` 设为 `"true"` 时，会出现两个子选项：

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `visual_input_moderation` | 启用 Bria 对上传图像的审核；被拦截的图像会在处理过程中被拒绝。（默认：False） | BOOLEAN | 是 | True<br>False |
| `visual_output_moderation` | 在返回放大后的图像之前对其进行审核。（默认：False） | BOOLEAN | 是 | True<br>False |

**约束条件：**

* 图像输入必须恰好包含一张图像。请连接单张图像，而不是批次。
* 图像的短边必须至少为 256 像素，宽高比最多为 15.9:1。请先裁剪极度狭长的图像，否则节点会报错停止。
* 大于 16.8 百万像素（4096x4096）的图像会报错，除非启用了 `auto_downscale`；启用后会先在放大前对图像进行缩小。
* 大于 70 百万像素的结果会报错，除非启用了 `auto_downscale`；启用后会自动降低倍数。

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `IMAGE` | 放大后的图像。 | IMAGE |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BriaUpscaleExact/zh.md)

---
**Source fingerprint (SHA-256):** `742dea806e8fd2ac108a17f4e9c75498b26eff92c4982de7b4b7ecbb4e6253a8`
