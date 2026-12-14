# Kling 4.5 Draft to Final

将 Kling 4.5 480p 草稿渲染为同一视频的 1080p 版本，保持相同的镜头、运动和音频。提供 480p Kling 4.5 文生视频或图生视频运行的 `draft_id` 输出，或粘贴的草稿 ID。每次运行都会按草稿时长以 1080p 费率再次计费。

## 输入

### 通用输入

| 参数 | 描述 | 数据类型 | 必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `model` | 模型选择器。`"kling-4.5-preview"` 用于将草稿最终渲染为 1080p。选择模型后，下方会显示其输入项。 | DYNAMIC_COMBO | 是 | `"kling-4.5-preview"` |

### kling-4.5-preview 输入

当 `model` 设置为 `"kling-4.5-preview"` 时，会显示这些输入项。

| 参数 | 描述 | 数据类型 | 必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | Kling 4.5 文生视频或图生视频在 480p 下的 `draft_id` 输出，或粘贴的草稿 ID。将该节点的 seed 控件设为固定，否则下一次运行会生成新草稿，而不是复用你已查看的草稿。草稿可在 14 天内完成最终渲染。默认：空字符串。 | STRING | 是 | - |
| `resolution` | 渲染最终视频的分辨率。Kling 4.5 Draft to Final 仅渲染 1080p。 | COMBO | 是 | `"1080p"` |

**约束与行为：**

* `draft_id` 必须是非空字符串。
* 草稿创建后可在 14 天内完成最终渲染。

## 输出

| 输出名 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `video` | 生成的视频，任务完成后从提供商处下载。 | VIDEO |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/zh.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
