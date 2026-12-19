# Hi3D：紋理模型

使用 Hi3D 以單張參考圖片為現有 GLB 模型上色。幾何結構保持不變，僅表面有所變化，因此無需重新網格化即可為掃描模型或黏土模型重新上材質。

## 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|------|------|----------|------|------|
| `model_3d` | 任意 GLB 模型，無論是否帶有紋理。幾何結構會保持不變。 | FILE3D | 是 | GLB |
| `影像` | 提供新色彩的參考圖片。 | IMAGE | 是 | 單張圖片 |
| `模型` | 紋理解析度等級。`"Flash"` 會寫入 4096 像素的紋理，`"Quality"` 則為 8192 像素（預設：`"Quality"`）。 | COMBO | 是 | `"Flash"`<br>`"Quality"` |
| `pbr` | 加入金屬度-粗糙度貼圖（預設：True）。 | BOOLEAN | 是 | True 或 False |
| `種子` | 控制節點是否重新執行的種子；無論種子為何，結果皆為非確定性（預設：42）。 | INT | 是 | 0 至 2147483647 |

**注意：** 輸入必須是 GLB 檔案。此節點會在上傳前檢查格式，並拒絕其他格式。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|----------|------|----------|
| `GLB` | 重新上色後的 GLB 格式模型。 | FILE3DGLB |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `50dad7242d6389d6dc99b4fbbb1ec3d750efb3d6d71a279ebe3ea9f7e3fa0cc3`
