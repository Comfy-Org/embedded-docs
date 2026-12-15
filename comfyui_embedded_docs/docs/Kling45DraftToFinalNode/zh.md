# Kling 4.5 Draft to Final

将 Kling 4.5 480p 草稿渲染为相同的 1080p 视频，保持相同的镜头、运动和音频。提供 480p Kling 4.5 文生视频或图生视频运行的 `draft_id` 输出，或粘贴草稿 ID。每次运行都会按草稿长度的 1080p 费率再次计费。

## 输入

### 通用输入

| 参数 | 描述 | 数据类型 | 是否必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `model` | 模型选择器。`"kling-4.5-preview"` 将草稿最终确定为 1080p。选择模型后，下方会显示其输入。 | DYNAMIC_COMBO | 是 | `"kling-4.5-preview"` |

### kling-4.5-preview 输入

当 `model` 设置为 `"kling-4.5-preview"` 时，会出现这些输入。

| 参数 | 描述 | 数据类型 | 是否必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | 480p Kling 4.5 文生视频或图生视频运行的 `draft_id` 输出，或粘贴的草稿 ID。在生成草稿之前，将该节点的种子控件设置为固定；之后更改控件不会恢复已审查的种子，因此下一次运行会生成新草稿，而不是重用已审查的草稿。草稿可在 14 天内最终确定。默认值：空字符串。 | STRING | 是 | - |
| `resolution` | 渲染的最终视频分辨率。Kling 4.5 Draft to Final 仅渲染 1080p。 | COMBO | 是 | `"1080p"` |

**约束和行为：**

* `draft_id` 必须是非空字符串。
* 草稿创建后可在 14 天内最终确定。

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `video` | 生成的视频，任务完成后从提供商处下载。 | VIDEO |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/zh.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
