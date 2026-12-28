# Gemini Nano Banana 3 SVG

Gemini Nano Banana 3 SVG 節點可將設計轉換為可編輯的分層 SVG、編輯現有的 SVG 設計，或使用 Gemini Nano Banana 3 的 SVG 分層模式，從文字提示建立新的設計。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|------|------|----------|------|------|
| `影像` | 可選的設計，用於轉換或作為參考影像，最多 14 張。可擴充插槽：將影像連接到 `image_1` 至 `image_14`。 | AUTOGROW | 是 | 最多 14 張影像 |
| `提示詞` | 描述要建立的 SVG，或要套用到輸入設計的轉換與編輯（預設：空，至少 1 個字元）。 | STRING | 是 | 多行文字（至少 1 個字元） |
| `解析度` | 放大或列印時，嵌入 SVG 中照片的銳利度。兩者在正常尺寸下看起來相同。 | COMBO | 是 | `"1K"`<br>`"2K"` |
| `思考層級` | 較高等級會增加更多向量細節，但耗時更長且成本更高（預設：`"MEDIUM"`）。 | COMBO | 是 | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `種子` | 模型會忽略 `seed`。變更它可讓節點以相同輸入再次執行（預設：42）。 | INT | 是 | 0 至 18446744073709551615 |
| `系統提示詞` | 決定 AI 行為的基礎指示（預設：內建的 Gemini 影像系統提示）。 | STRING | 否 | 多行文字 |

**注意：** 提示必須包含至少一個非空白字元。`system_prompt` 是進階輸入；當其為空時，不會傳送系統指示。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|----------|------|----------|
| `svg` | 產生的分層 SVG 文件。 | SVG |
| `影像` | Google 自身對最終設計的渲染結果。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3SVG/zh-TW.md)

---
**Source fingerprint (SHA-256):** `7e245f690130f5086b7f407f774cb5e607c4e5081af0ffaa84cf0901178d4f07`
