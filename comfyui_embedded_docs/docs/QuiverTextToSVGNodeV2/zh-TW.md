# Quiver 文字轉 SVG

使用 Quiver AI 從文字提示生成可縮放向量圖形（SVG）。可選的參考影像與樣式指示可引導生成過程。

選擇 `model` 會顯示下方列出的模型特定參數。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `模型` | 用於 SVG 生成的模型。 | DYNAMIC_COMBO | 是 | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `prompt` | 所需 SVG 輸出的文字描述。必須至少包含一個字元（預設：空）。 | STRING | 是 | 任意文字 |
| `instructions` | 額外的樣式或格式指引。可選的進階參數（預設：空）。 | STRING | 否 | 任意文字 |
| `reference_images` | 可擴充的插槽：連接一個或多個可選的參考影像（`ref_1`、`ref_2`、...），用以引導生成。影像數量上限為 14。 | IMAGE | 否 | 最多 14 張 |
| `width` | 輸出 SVG 畫布（viewBox）的寬度，以使用者單位為單位。同時設定 `width` 與 `height` 可控制輸出尺寸與長寬比；將任一項保留為 0 可讓模型自行選擇，通常會得到正方形畫布。進階參數（預設：0）。 | INT | 是 | 0 至 8192 |
| `height` | 輸出 SVG 畫布（viewBox）的高度，以使用者單位為單位。同時設定 `width` 與 `height` 可控制輸出尺寸與長寬比；將任一項保留為 0 可讓模型自行選擇，通常會得到正方形畫布。進階參數（預設：0）。 | INT | 是 | 0 至 8192 |
| `seed` | 用於決定節點是否應重新執行的種子；無論種子值為何，實際結果都是不確定的。此參數具有「生成後控制」功能（預設：42）。 | INT | 是 | 0 至 2147483647 |

### 模型特定輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `reasoning_effort` | 模型在繪製前投入多少推理。較高的等級可改善細節，但會消耗更多 token。（預設：`"high"`）。 | COMBO | 是 | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | 隨機性控制。數值越高隨機性越大。`"arrow-2-telos"` 或 `"arrow-2.5-telos"` 模型不使用此參數。進階參數（預設：1.0）。 | FLOAT | 是 | 0.0 至 2.0（步進值：0.1） |
| `top_p` | 核取樣參數。`"arrow-2-telos"` 或 `"arrow-2.5-telos"` 模型不使用此參數。進階參數（預設：1.0）。 | FLOAT | 是 | 0.05 至 1.0（步進值：0.05） |
| `presence_penalty` | Token 存在懲罰。`"arrow-2-telos"` 或 `"arrow-2.5-telos"` 模型不使用此參數。進階參數（預設：0.0）。 | FLOAT | 是 | -2.0 至 2.0（步進值：0.1） |

**注意：** `reference_images` 的數量上限為 14。將 `width` 或 `height` 保留為 0 可讓模型自行選擇畫布尺寸。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `SVG` | 生成的 SVG 輸出。 | SVG |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverTextToSVGNodeV2/zh-TW.md)

---
**Source fingerprint (SHA-256):** `a76184592a0c3a24d2758056e0823d8aa8e2684c27659caa2ee1772131cf8d8c`
