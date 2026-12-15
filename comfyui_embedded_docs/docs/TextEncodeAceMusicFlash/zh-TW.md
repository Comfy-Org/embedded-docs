# ACE Music Flash Generate Music

將 `caption` 與歌詞轉換為 ACE Music v1 Flash 模型的音訊條件，從文字生成音樂 token，並回報這些 token 涵蓋多少秒的音訊。此條件與回傳的長度會饋入取樣路徑：將 `seconds` 連接到 Empty ACE Music Flash Latent Audio，使空白潛在與生成的音樂相符。

## 輸入

選擇 `plan_mode` 會決定安排計畫是由此處的模型撰寫，或取自你提供的文字。

### 通用輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML 計畫的生成方式：`generate` 會要求語言模型撰寫計畫；`use supplied plan` 則採用你撰寫或連接的計畫。 | DYNAMIC_COMBO | 否 | `"generate"`<br>`"use supplied plan"` |
| `clip` | ACE Music Flash CLIP 模型，用於將 `caption`、歌詞與樂譜分詞，並編碼生成的音樂 token。 | CLIP | 是 | 不適用 |
| `caption` | 要生成之音樂的描述，例如曲風、情緒、樂器與節奏。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `lyrics` | 要演唱的歌詞。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `duration` | 最長持續時間（秒）。歌曲可能提前結束（預設：30）。 | FLOAT | 是 | 0.08 至 600（步進值：0.04） |
| `seed` | 控制生成的隨機種子（預設：0）。 | INT | 是 | 0 至 18446744073709551615 |
| `use_abc` | 若 `abc` 輸入為空，則在此生成樂譜（預設：False）。進階設定。 | BOOLEAN | 是 | True<br>False |
| `abc` | 連接來自 Generate ABC 的樂譜、貼上樂譜，或留空。啟用 `use_abc` 時，空白輸入會讓此節點在此生成樂譜；停用 `use_abc` 時，空白輸入會生成沒有樂譜的音樂（預設：空）。 | STRING | 否 | 多行文字 |
| `music_temperature` | 音樂階段的取樣溫度。較低的值會生成較可預測的音樂（預設：1.0）。可選進階設定。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `music_top_k` | 音樂階段保留的最高機率 token 數量（預設：100）。可選進階設定。 | INT | 否 | 1 至 1000 |
| `music_top_p` | 音樂階段的核取樣機率（預設：0.95）。可選進階設定。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `music_repetition_penalty` | 音樂階段套用的重複懲罰（預設：1.2）。可選進階設定。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `music_penalty_window` | 音樂階段中檢查重複的最近 token 數量（預設：50）。設為零會停用懲罰。可選進階設定。 | INT | 否 | 0 至 100 |
| `abc_temperature` | 樂譜階段的取樣溫度，於此處生成樂譜時使用（預設：0.7）。可選進階設定。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `abc_top_k` | 樂譜階段保留的最高機率 token 數量（預設：30）。可選進階設定。 | INT | 否 | 1 至 1000 |
| `abc_top_p` | 樂譜階段的核取樣機率（預設：0.9）。可選進階設定。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `abc_repetition_penalty` | 樂譜階段套用的重複懲罰（預設：1.005）。可選進階設定。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `abc_penalty_window` | 樂譜階段中檢查重複的最近 token 數量（預設：100）。設為零會停用懲罰。可選進階設定。 | INT | 否 | 0 至 100 |
| `loop_depth` | 每個生成的 token 通過語言模型共享層的次數（預設：2）。可選進階設定。 | INT | 否 | 1 至 20 |

### 生成計畫輸入

當 `plan_mode` 設為 `generate` 時，會顯示這些輸入。

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | 計畫階段的取樣溫度（預設：1.0）。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `plan_top_k` | 計畫階段保留的最高機率 token 數量（預設：30）。 | INT | 否 | 1 至 1000 |
| `plan_top_p` | 計畫階段的核取樣機率（預設：0.9）。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `plan_repetition_penalty` | 計畫階段套用的重複懲罰（預設：1.0）。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `plan_penalty_window` | 計畫階段中檢查重複的最近 token 數量（預設：0）。設為零會停用懲罰。 | INT | 否 | 0 至 100 |

### 使用提供的計畫輸入

當 `plan_mode` 設為 `use supplied plan` 時，會顯示這些輸入。

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan` | 要使用的 YAML 計畫。請以區塊樣式 YAML 撰寫，且不要包含文件結尾標記（`...`），因為一旦加入 `duration:` 行，單行流程映射或尾隨的 `...` 就會失敗；或者連接 ACE Music Flash Generate ABC 的 `plan` 輸出。若留空，模型會改為撰寫計畫。`duration` 輸入會取代計畫中的任何 `duration:` 行，無論計畫是提供或生成的（預設：空）。 | STRING | 否 | 多行文字 |

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `CONDITIONING` | 存放模型所生成音樂 token 的音訊條件。 | CONDITIONING |
| `seconds` | 生成音樂的長度（秒），依據生成的音訊碼數量計算。 | FLOAT |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/zh-TW.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
