# Bria Upscale Exact

使用 Bria Upscale Exact 將影像放大至最高 4 倍，它會保留原始細節，而不是創造新的紋理。接受最高 16.8 百萬像素的輸入，結果可達 70 百萬像素。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `image` | 要放大的影像。每次執行只能有一張影像；批次會被拒絕。 | IMAGE | 是 | 單張圖片 |
| `upscale_factor` | 將影像寬度和高度相乘的倍數。輸出限制為 70 百萬像素。（預設：2.0） | FLOAT | 是 | 1.0 至 4.0（步進值：0.1） |
| `seed` | 種子控制模型新增的細節；相同的種子和影像會得到相同結果。（預設：42） | INT | 是 | 1 至 4294967295 |
| `auto_downscale` | 當輸出會超過 70 百萬像素時降低倍數，並先將超過 16.8 百萬像素的影像縮小。（預設：False） | BOOLEAN | 是 | True<br>False |
| `moderation` | 審核設定。設為 `"true"` 會顯示 `visual_input_moderation` 和 `visual_output_moderation`，兩者預設皆關閉。 | DYNAMIC_COMBO | 是 | `"false"`<br>`"true"` |

當 `moderation` 設為 `"true"` 時，會出現兩個子選項：

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `visual_input_moderation` | 在將上傳的影像傳送至 Bria 之前對其進行審核。（預設：False） | BOOLEAN | 是 | True<br>False |
| `visual_output_moderation` | 在傳回放大後的影像之前對其進行審核。（預設：False） | BOOLEAN | 是 | True<br>False |

**限制條件：**

* 影像輸入必須恰好包含一張影像。請連接單張影像，而不是批次。
* 影像的短邊必須至少為 256 像素，且長寬比最多可為 15.9:1。請先裁切極度細長的影像，否則節點會因錯誤而停止。
* 大於 16.8 百萬像素（4096x4096）的影像會引發錯誤，除非啟用 `auto_downscale`；在該情況下，影像會先縮小再放大。
* 結果大於 70 百萬像素會引發錯誤，除非啟用 `auto_downscale`；在該情況下，倍數會自動降低。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `IMAGE` | 放大後的影像。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BriaUpscaleExact/zh-TW.md)

---
**Source fingerprint (SHA-256):** `742dea806e8fd2ac108a17f4e9c75498b26eff92c4982de7b4b7ecbb4e6253a8`
