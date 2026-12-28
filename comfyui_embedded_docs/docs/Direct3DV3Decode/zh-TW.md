# Direct3D-V3 解碼

Direct3D-V3 Decode 節點會使用 Surface Nets，在輸入網格的框架中擷取取樣 SDF 的表面。它會將 Direct3D-V3 取樣步驟產生的 latent 轉換回網格。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `樣本` | 要解碼的取樣 SDF latent 列。每一列會置於其來源網格的框架中。 | LATENT | 是 | N/A |

**注意：** 當批次包含一個 latent 列時，輸出為單一網格；多個列會打包成可變網格批次。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `網格` | 擷取出的表面網格。 | MESH |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Decode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `223113801987132073fcccecf5e5f90bd005c205508cd20283a253313c895c49`
