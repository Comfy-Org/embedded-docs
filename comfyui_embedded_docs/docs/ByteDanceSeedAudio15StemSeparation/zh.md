# ByteDance Seed Audio 1.5 Stem Separation

使用 ByteDance Seed Audio 1.5 将音频拆分为人声轨、音效轨和音乐轨。该节点最适合处理对话、电影和视频；歌曲通常会被 ByteDance 的内容过滤器拒绝。

## 输入

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `audio` | 要分离的音频，2 秒到 6 分钟。多声道输入仅使用第一个声道。 | AUDIO | 是 | 2 秒到 6 分钟 |
| `seed` | 种子控制节点是否应重新运行；无论种子如何，结果都是非确定性的。（默认：42） | INT | 是 | 0 到 2147483647 |

**约束：**

* 音频长度必须在 2 秒到 6 分钟之间。
* 多声道音频在上传前会混合为第一个声道。
* 当服务返回少于三条轨道时，节点会报错停止；当内容过滤器拒绝输入时就会出现这种情况，例如许多歌曲。

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `vocals` | 分离出的人声（语音或歌唱）轨。 | AUDIO |
| `effects` | 分离出的音效轨。 | AUDIO |
| `music` | 分离出的背景音乐轨。 | AUDIO |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/zh.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
