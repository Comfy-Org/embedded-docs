# Topaz Video Enhance

Topaz Video Enhance 節點會使用 Topaz Starlight 或 Astra 模型將影片放大至 FullHD 或 4K，並可透過影格插值使動作更流暢。請選擇 `upscaler_model`、`interpolation_model` 或兩者皆選；此節點會將影片傳送至 Topaz API，並回傳增強後的結果。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `video` | 要處理的輸入影片。 | VIDEO | 是 | - |
| `upscaler_model` | 用於放大影片的模型。每個選項會在下方顯示各自的子參數；選擇 `"Disabled"` 會關閉放大，只保留影格插值。 | DYNAMIC_COMBO | 是 | `"Starlight 2.7"`<br>`"Starlight Fast 3"`<br>`"Astra 2"`<br>`"Disabled"` |
| `interpolation_model` | 用於插值影格的模型。選擇 `"Disabled"` 會關閉插值。 | DYNAMIC_COMBO | 是 | `"Disabled"`<br>`"apo-8"` |

以下各節列出每個非停用選項所顯示的子參數。

### Starlight 2.7 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `upscaler_resolution` | 放大的目標輸出解析度。4K 限制為 2000 個輸入影格。 | COMBO | 是 | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `sharpness` | 放大的銳利度；較低的值會呈現較柔和的觀感（預設：5）。 | INT | 是 | 1 至 5 |

### Starlight Fast 3 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `upscaler_resolution` | 放大的目標輸出解析度。 | COMBO | 是 | `"FullHD (1080p)"`<br>`"4K (2160p)"` |

### Astra 2 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `upscaler_resolution` | 放大的目標輸出解析度。Astra 2 限制為 1500 個輸入影格。 | COMBO | 是 | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `creativity` | 0 會忠實保留來源，1 會加入最多新細節（預設：0.5）。 | FLOAT | 是 | 0.0 至 1.0（步進值：0.1） |
| `prompt` | 描述影片中的內容，而不是提供指令（預設：空白）。 | STRING | 是 | 多行文字 |
| `sharp` | 放大前來源的銳利度：0 會使其模糊，0.5 保持不變，1 會使其銳化（預設：0.5）。進階設定。 | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |
| `realism` | 將結果拉向攝影般的真實感；0 使用模型預設值（預設：0.0）。進階設定。 | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |

### apo-8 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `interpolation_frame_rate` | 輸出影格率（預設：60）。 | INT | 是 | 15 至 240 |
| `interpolation_slowmo` | 套用至輸入影片的慢動作倍率。例如，2 會讓輸出速度慢兩倍，並使持續時間加倍（預設：1）。進階設定。 | INT | 是 | 1 至 16 |
| `interpolation_duplicate` | 分析輸入中的重複影格並將其移除（預設：False）。進階設定。 | BOOLEAN | 是 | False<br>True |
| `interpolation_duplicate_threshold` | 重複影格的偵測靈敏度（預設：0.01）。進階設定。 | FLOAT | 是 | 0.001 至 0.1（步進值：0.001） |

**重要限制：**

- 必須啟用 `upscaler_model` 或 `interpolation_model` 其中至少一個；若兩者皆為 `"Disabled"`，節點會引發錯誤。
- `"Starlight Fast 3"` 與 `"Astra 2"` 不支援 HDR 影片。請使用 `"Starlight 2.7"` 或連接 SDR 影片。
- `"Starlight 2.7"` 在 `"4K (2160p)"` 下限制為 2000 個輸入影格。
- `"Astra 2"` 限制為 1500 個輸入影格，且其 `prompt` 最多接受 2000 個字元。
- `"FullHD (1080p)"` 將輸出短邊限制為 1080 像素、長邊限制為 1920 像素，而 `"4K (2160p)"` 將其限制為 2160 像素與 3840 像素。輸出會保留輸入的長寬比、縮放以符合上述限制，且其寬度與高度會取整為偶數。
- 若干參數（`sharp`、`realism`、`interpolation_slowmo`、`interpolation_duplicate`、`interpolation_duplicate_threshold`）在 UI 中標記為進階，且預設可能隱藏。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 套用所選放大與插值濾鏡後的增強影片。 | VIDEO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoEnhanceV3/zh-TW.md)

---
**Source fingerprint (SHA-256):** `6b426bd071edcaeced19fe66cb78807f50fd8e50a2ad61a0a6239b052557b0f2`
