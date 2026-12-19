# 無縫平鋪 (VAE)

讓 VAE 在編碼與解碼時將影像邊緣環繞，使平鋪影像沒有接縫。請與 Seamless Tiling 一起使用，它會以相同方式修補模型。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `vae` | 要修補的 VAE。 | VAE | 是 | - |
| `tile_x` | 環繞左右邊緣（預設：True）。 | BOOLEAN | 是 | True 或 False |
| `tile_y` | 環繞上下邊緣（預設：True）。 | BOOLEAN | 是 | True 或 False |

**注意：** 當影像不應平鋪時，將兩個選項都設為 false，這樣其相對邊緣就不會彼此混合。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `vae` | 已啟用邊緣環繞的修補後 VAE。 | VAE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTilingVAE/zh-TW.md)

---
**Source fingerprint (SHA-256):** `bfbdf592d3f211b00dbbbef603765e74b158d8a6d4ddfea2137aeb86747fdf8c`
