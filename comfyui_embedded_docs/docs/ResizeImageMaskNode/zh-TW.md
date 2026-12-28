# 調整影像／遮罩大小

Resize Image/Mask 節點提供多種變更輸入影像或遮罩尺寸的方法。它能依倍率縮放、設定特定尺寸、符合另一個輸入的尺寸，或根據像素數調整，並使用各種插值方法以維持品質。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `input` | 要調整尺寸的影像或遮罩。 | IMAGE 或 MASK | 是 | 不適用 |
| `resize_type` | 決定新尺寸所使用的方法。所需參數會隨所選類型而改變。 | COMBO | 是 | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | 縮放倍率。當 `resize_type` 為 `SCALE_BY` 時必填（預設：1.00）。 | FLOAT | 否 | 0.01 至 8.0 |
| `width` | 目標寬度，單位為像素。當 `resize_type` 為 `SCALE_DIMENSIONS` 或 `SCALE_WIDTH` 時必填（預設：512）。 | INT | 否 | 0 至 16384 |
| `height` | 目標高度，單位為像素。當 `resize_type` 為 `SCALE_DIMENSIONS` 或 `SCALE_HEIGHT` 時必填（預設：512）。 | INT | 否 | 0 至 16384 |
| `crop` | 當尺寸與長寬比不符時要套用的裁切方法。僅當 `resize_type` 為 `SCALE_DIMENSIONS` 或 `MATCH_SIZE` 時可用（預設："center"）。 | COMBO | 否 | `"disabled"`<br>`"center"` |
| `longer_size` | 影像長邊的目標尺寸。當 `resize_type` 為 `SCALE_LONGER_DIMENSION` 時必填（預設：512）。 | INT | 否 | 0 至 16384 |
| `shorter_size` | 影像短邊的目標尺寸。當 `resize_type` 為 `SCALE_SHORTER_DIMENSION` 時必填（預設：512）。 | INT | 否 | 0 至 16384 |
| `megapixels` | 目標總百萬像素數。當 `resize_type` 為 `SCALE_TOTAL_PIXELS` 時必填（預設：1.0）。 | FLOAT | 否 | 0.01 至 16.0 |
| `match` | 要讓輸入調整尺寸以符合其尺寸的影像或遮罩。當 `resize_type` 為 `MATCH_SIZE` 時必填。 | IMAGE 或 MASK | 否 | 不適用 |
| `multiple` | 讓寬度和高度可被其整除的數字；適用於潛在空間對齊（例如 8 或 64）。當 `resize_type` 為 `SCALE_TO_MULTIPLE` 或 `STRETCH_TO_MULTIPLE` 時必填（預設：8）。`SCALE_TO_MULTIPLE` 會調整為向下取整至最接近倍數的尺寸，該尺寸永遠不會大於輸入，並置中裁切至該尺寸；當某個維度小於 `multiple` 時，會回傳未變更的輸入。`STRETCH_TO_MULTIPLE` 會將每個維度向下調整至最接近的倍數而不裁切，但不會低於 `multiple`。 小於 `multiple` 的尺寸會增大至 `multiple`。 | INT | 否 | 1 至 16384 |
| `scale_method` | 用於縮放的插值演算法（預設："area"）。 | COMBO | 是 | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"`<br>`"ravu"` |

**注意：** `crop` 參數僅在 `resize_type` 設為 `SCALE_DIMENSIONS` 或 `MATCH_SIZE` 時可用且相關。使用 `SCALE_WIDTH` 或 `SCALE_HEIGHT` 時，另一個維度會自動縮放以維持原始長寬比。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `resized` | 調整尺寸後的影像或遮罩，資料類型與輸入相同。 | IMAGE 或 MASK |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `6155e5d5d98a2c7b14099bb42f4234f8da1a0fe714a10c16096546fbf6ad0a8c`
