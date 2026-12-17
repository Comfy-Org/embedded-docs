# 無縫平鋪

讓模型透過在影像邊緣周圍環繞注意力，產生可無縫平鋪的影像。請搭配 Seamless Tiling (VAE)，讓解碼時也能環繞邊緣。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|------|------|----------|------|------|
| `模型` | 要修補的模型。 | MODEL | 是 | - |
| `tile_x` | 在左右邊緣環繞注意力（預設：True）。 | BOOLEAN | 是 | True 或 False |
| `tile_y` | 在上下邊緣環繞注意力（預設：True）。 | BOOLEAN | 是 | True 或 False |

**注意：** 支援的模型包括 Flux.1、Flux.3、Krea 2、Qwen Image 與 Qwen Image Edit、Qwen Image 2.1、Z-Image、Ideogram 4 與 4.6、MOSS-Image、MiniMax H3（每個影片影格都會環繞）以及 MiniMax H3 Image。若 `tile_x` 與 `tile_y` 都關閉，此修補不會有任何作用。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|----------|------|----------|
| `model` | 已啟用邊緣環繞的修補後模型。 | MODEL |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTiling/zh-TW.md)

---
**Source fingerprint (SHA-256):** `95def701c14f4575da917f0e869bea1a679e05af08720f44d171d7bc86de336b`
