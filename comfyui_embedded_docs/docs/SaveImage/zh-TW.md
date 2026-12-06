# 儲存圖片

SaveImage 節點會將輸入影像儲存為 PNG 檔案至你的 ComfyUI 輸出目錄。它可將工作流中繼資料（例如提示詞）嵌入每個儲存的檔案中，並會原樣傳回影像，因此這些影像仍可供其他節點使用。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `影像` | 要儲存的影像。 | IMAGE | 是 | - |
| `檔名前綴` | 要儲存檔案的前綴。這可以包含格式化資訊，例如 `%date:yyyy-MM-dd%` 或 `%Empty Latent Image.width%`，以納入來自節點的值（預設值："ComfyUI"）。 | STRING | 是 | - |

此節點也會接收兩個隱藏輸入：`prompt` 與 `extra_pnginfo`，這些輸入會由 ComfyUI 自動填入工作流提示詞與額外 PNG 資訊。當啟用中繼資料時，這些資訊會以文字中繼資料的形式嵌入每個儲存的 PNG 檔案中。

每個儲存影像的檔案名稱由 `filename_prefix`、可選的 `%batch_num%` 預留位置（會替換為該影像在批次中的位置），以及一個五位數計數器組成，例如 `ComfyUI_00001_.png`。影像會以 PNG 壓縮層級 4 寫入。

**注意：** 前綴可以包含佔位符，它們會被替換成對應的值：`%date:yyyy-MM-dd%` 替換為日期，`%Empty Latent Image.width%` 替換為另一個節點的元件值，`%width%`、`%height%`、`%year%`、`%month%`、`%day%`、`%hour%`、`%minute%`、`%second%` 替換為影像尺寸和時間值。日期與節點值佔位符由 ComfyUI 介面在加入佇列時填寫，因此只有直接把前綴輸入該欄位時才會展開；透過連線傳入的前綴會跳過這一步，因此這些佔位符維持原樣，而尺寸與時間佔位符仍由後端替換。例外：啟用 **Run widget replace on values** 的 Primitive 節點會在傳送前置詞前展開日期與節點值佔位符，此時連結傳入的值不再是字面值。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `images` | 原始輸入影像，在儲存至磁碟後會原樣傳回。 | IMAGE |
| `ui` | 僅供 UI 使用的結果，包含已儲存影像檔案的清單（檔案名稱、子資料夾與類型），用於前端顯示。 | UI_RESULT |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SaveImage/zh-TW.md)

---
**Source fingerprint (SHA-256):** `4a718495fd0801304d2bc3afee859e6b9839f9aba8e929bb9ba90ae6a229a750`
