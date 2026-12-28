# Meshy：編輯模型

Meshy: Edit Model 節點會使用 Meshy API，根據一句話提示詞重塑無貼圖的 Meshy 模型。結果是一個新的無貼圖高面數 GLB，Texture Model 節點可直接為其加上貼圖。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `meshy_task_id` | 無貼圖 Meshy 模型的任務 ID：Text to Model、關閉貼圖的 Image 或 Multi-Image to Model，或先前的編輯。有貼圖、Smart Topology 與低面數的模型會被拒絕。請連接此參數或 `model_3d` 其中之一。 | MESHY_TASK_ID, STRING | 否 | 不適用 |
| `model_3d` | 要用來編輯的無貼圖且水密 GLB 檔案（代替任務 ID）；Meshy 會拒絕有貼圖的檔案與有孔洞的檔案。請連接此參數或 `meshy_task_id` 其中之一。 | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | 否 | 不適用 |
| `參考圖片` | 最多 5 張影像，用來顯示變更後的樣貌。可擴充插槽：將影像連接到 `image_1` 至 `image_5`。 | AUTOGROW | 否 | 最多 5 張影像 |
| `提示詞` | 用一句話描述形狀變更：新增、移除、放大或重塑某個部位。整個模型可能會改變。若要變更顏色或材質，請使用 Texture Model。 | STRING | 是 | 1 至 600 個字元 |
| `種子` | 不會傳送給 Meshy。變更此值即可使用相同輸入再次執行編輯（預設：42）。 | INT | 是 | 0 至 2147483647 |

**注意：** 請只連接 `meshy_task_id` 與 `model_3d` 其中之一。`model_3d` 僅接受 GLB 檔案。參考影像可以批次處理；總影格數會計入最多 5 張的限制。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `meshy_task_id` | 編輯後模型的任務 ID，供後續 Meshy 節點使用。 | MESHY_TASK_ID, STRING |
| `GLB` | 無貼圖的高面數 GLB。Texture Model 會直接採用；由於它超過骨架綁定限制，Rig Model 會拒絕它。 | FILE3DGLB |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyEditModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `abcdf95c0dfbfed13bad5b789db900b01efe46cbc0118b25ce3e09179f3c8abf`
