# Ideogram 4.6 Magic Prompt

Ideogram 4.6 Magic Prompt 節點會將簡短提示詞擴展為 Ideogram 4.6 所讀取的結構化 JSON 說明文字，並以 magic prompt LoRA 訓練時的方式對其進行提示。連接參考影像後，則改為撰寫編輯指令說明文字；第一張影像即被編輯的影像。說明文字會以單行 JSON 字串回傳，供在未使用 LoRA 的情況下執行的文字編碼器使用。

## 輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `clip` | 已套用 magic prompt LoRA 的 Qwen3-VL-8B。請使用未套用 LoRA 的文字編碼器對說明文字進行編碼。 | CLIP | 是 | N/A |
| `prompt` | 要擴展的簡短提示詞；連接參考影像時則為編輯請求。支援多行輸入與動態提示詞。 | STRING | 是 | 任意文字 |
| `width` | 輸出寬度。僅會使用其長寬比，且僅在未連接參考影像時使用。未提供寬度與高度時，說明文字生成回合會自行選擇取景。 | INT | 否 | 16 至 16384（步進值：16） |
| `height` | 輸出高度。僅會使用其長寬比，且僅在未連接參考影像時使用。 | INT | 否 | 16 至 16384（步進值：16） |
| `seed` | 用於取樣說明文字的種子（預設：0）。 | INT | 是 | 0 至 18446744073709551615 |
| `max_length` | 每次說明文字生成回合所產生的最大 token 數（預設：2048）。進階輸入。 | INT | 是 | 1 至 32768 |
| `temperature` | 取樣溫度；0 使用貪婪解碼（預設：0.7）。預設值為該 LoRA 的取樣設定。進階輸入。 | FLOAT | 是 | 0.0 至 2.0（步進值：0.01） |
| `top_k` | Top-k 取樣截止值（預設：20）。進階輸入。 | INT | 是 | 0 至 1000 |
| `top_p` | Top-p 取樣截止值（預設：0.8）。進階輸入。 | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |
| `images` | 可增長的參考影像；第一張為被編輯的影像，且順序與 ReferenceLatent 鏈結相符。 | AUTOGROW | 否 | 0 至 50 張影像 |

**注意：** `width` 與 `height` 的長寬比會化簡至最簡形式，並限制在 1:6 至 6:1 之間，也就是該 LoRA 訓練時使用的範圍。未連接參考影像時，節點會向模型請求兩次：第一次是在要求的長寬比下取得結構化簡要說明，第二次是取得 JSON 說明文字，因此 `max_length` 會套用於每個回合。

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `caption` | 以單行字串表示的結構化 JSON 說明文字。未連接參考影像時，它會包含 `high_level_description` 與 `compositional_deconstruction`；連接參考影像時，則包含 `instruction_caption`，以及變更清單與保持不變清單。 | STRING |

## 限制與局限

- 當模型未回傳有效的 JSON 時，節點會引發錯誤。請選擇其他種子或提高 `max_length`。
- 連接參考影像時，不會讀取模型回報的目標畫布比例：輸出尺寸來自 latent。
- 邊界框與其他座標欄位會從說明文字中移除，物件上的文字則保留為獨立元素。

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/zh-TW.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
