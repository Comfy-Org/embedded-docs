# Direct3D-V3 上採樣階段

Direct3D-V3 Upsample Stage 節點會從上一階段取樣的潛在變數設定串聯的下一階段：它會解碼該潛在變數，並以更高解析度將網格體素化，同時重複使用第一階段的影像特徵。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `正向` | 上一階段的正向條件。 | CONDITIONING | 是 | 不適用 |
| `樣本` | 上一階段取樣的潛在變數。 | LATENT | 是 | 不適用 |
| `解析度` | 此階段的 SDF 網格；請使用相同解析度的模型（預設：`"1024"`）。 | COMBO | 是 | `"1024"`<br>`"1536"` |

**注意：** `positive` 輸入必須來自 Direct3D-V3 Conditioning 節點或先前的 Upsample Stage，否則此節點會引發錯誤。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `正向` | 此階段的正向條件。 | CONDITIONING |
| `負向` | 此階段的負向條件。 | CONDITIONING |
| `LATENT` | 為此階段產生的潛在變數，用於饋入取樣器；取樣後的潛在變數傳給下一個 Upsample Stage 節點。 | LATENT |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3UpsampleStage/zh-TW.md)

---
**Source fingerprint (SHA-256):** `2cde6240d7960bac894d1783dffb9397108798f4e68ab4f79cd3fce62808dff7`
