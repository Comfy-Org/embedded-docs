# Quiver 影像轉 SVG

使用 Quiver AI 將點陣影像向量化為可縮放的向量圖形（SVG）。影像會傳送至 Quiver AI 的 API，並由該 API 傳回向量化結果。

選取 `model` 會顯示下方列出的模型特定參數。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `模型` | 用於 SVG 向量化的模型。 | DYNAMIC_COMBO | 是 | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `image` | 要向量化的輸入影像。 | IMAGE | 是 | 不適用 |
| `auto_crop` | 自動裁切至主要主體。進階參數（預設：False）。 | BOOLEAN | 是 | `True`<br>`False` |
| `target_size` | 向量化前套用至輸入影像的方形縮放尺寸，單位為像素。0 會保留來源尺寸，與強制縮放相比，這樣向量化會更乾淨；任何低於 128 的其他數值都會被限制為 128。此參數不會設定輸出畫布；請使用 `width` 與 `height` 來設定。進階參數（預設：0）。 | INT | 是 | 0 至 4096 |
| `width` | 輸出 SVG 畫布（viewBox）的寬度，以使用者單位表示。同時設定 `width` 與 `height` 可控制輸出尺寸與長寬比；將任一個保留為 0，可讓模型選擇，通常會產生正方形畫布。進階參數（預設：0）。 | INT | 是 | 0 至 8192 |
| `height` | 輸出 SVG 畫布（viewBox）的高度，以使用者單位表示。同時設定 `width` 與 `height` 可控制輸出尺寸與長寬比；將任一個保留為 0，可讓模型選擇，通常會產生正方形畫布。進階參數（預設：0）。 | INT | 是 | 0 至 8192 |
| `seed` | 用於決定節點是否應重新執行的種子；無論種子值為何，實際結果都是非確定性的。此參數具有「生成後控制」功能（預設：42）。 | INT | 是 | 0 至 2147483647 |

### 模型特定輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `reasoning_effort` | 模型在繪圖前花費的推理量。較高等級可改善細節，但會消耗更多 token。（預設：`"high"`）。 | COMBO | 是 | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | 隨機性控制。數值越高，隨機性越大。`"arrow-2-telos"` 或 `"arrow-2.5-telos"` 模型不會使用此參數。進階參數（預設：1.0）。 | FLOAT | 是 | 0.0 至 2.0（步進值：0.1） |
| `top_p` | 核取樣參數。`"arrow-2-telos"` 或 `"arrow-2.5-telos"` 模型不會使用此參數。進階參數（預設：1.0）。 | FLOAT | 是 | 0.05 至 1.0（步進值：0.05） |
| `presence_penalty` | token 存在懲罰。`"arrow-2-telos"` 或 `"arrow-2.5-telos"` 模型不會使用此參數。進階參數（預設：0.0）。 | FLOAT | 是 | -2.0 至 2.0（步進值：0.1） |

**注意：** `target_size` 會在向量化前套用，且不會變更輸出畫布。將 `width` 或 `height` 保留為 0，可讓模型選擇畫布尺寸。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `SVG` | 向量化後的 SVG 輸出。 | SVG |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverImageToSVGNodeV2/zh-TW.md)

---
**Source fingerprint (SHA-256):** `3531975fd46f5514e6d13b73bbbda413b7a08d8e36afeea73945ae7ea68d7216`
