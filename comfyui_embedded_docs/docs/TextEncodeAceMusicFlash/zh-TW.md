# ACE Music Flash Generate Music

將 `caption` 與 `lyrics` 轉換為 ACE Music v1 Flash 模型的音訊條件，從文字生成音樂 token，並回報這些 token 涵蓋多少秒的音訊。條件與傳回的長度會饋入取樣路徑：將 `seconds` 連接到 Empty ACE Music Flash Latent Audio，讓空白潛在符合生成的音樂。

## 輸入

選擇 `plan_mode` 會決定編曲計畫是由此處的模型撰寫，或取自你提供的文字。

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML 計畫的產生方式：`generate` 會要求語言模型撰寫計畫，`use supplied plan` 則改用你撰寫或連接的計畫。 | DYNAMIC_COMBO | 否 | `"generate"`<br>`"use supplied plan"` |
| `clip` | ACE Music Flash CLIP 模型，用於將 `caption`、`lyrics` 與樂譜進行 token 化，並編碼生成的音樂 token。 | CLIP | 是 | N/A |
| `caption` | 要生成之音樂的描述，例如類型、情緒、樂器與節奏。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `lyrics` | 要演唱的歌詞。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `duration` | 最長持續時間，以秒為單位。歌曲可以提前結束（預設：30）。 | FLOAT | 是 | 0.08 至 600（步進值：0.04） |
| `seed` | 控制生成的隨機種子（預設：0）。 | INT | 是 | 0 至 18446744073709551615 |
| `use_abc` | 若 ABC 輸入為空，則在此生成樂譜（預設：False）。進階設定。 | BOOLEAN | 是 | True<br>False |
| `abc` | 連接 Generate ABC 的樂譜、貼上樂譜，或留空。啟用 `use_abc` 時，空輸入會讓此節點在此生成樂譜；停用 `use_abc` 時，空輸入會產生沒有樂譜的音樂（預設：空）。 | STRING | 否 | 多行文字 |
| `music_temperature` | 音樂階段的取樣溫度。數值越低，生成的音樂越可預測（預設：1.0）。選填進階設定。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `music_top_k` | 音樂階段保留的最高機率 token 數量（預設：100）。選填進階設定。 | INT | 否 | 1 至 1000 |
| `music_top_p` | 音樂階段的核取樣機率（預設：0.95）。選填進階設定。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `music_repetition_penalty` | 音樂階段套用的重複懲罰（預設：1.2）。選填進階設定。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `music_penalty_window` | 音樂階段中檢查重複的最近 token 數量（預設：50）。設為 0 可停用懲罰。選填進階設定。 | INT | 否 | 0 至 100 |
| `abc_temperature` | 樂譜階段的取樣溫度，於在此生成樂譜時使用（預設：0.7）。選填進階設定。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `abc_top_k` | 樂譜階段保留的最高機率 token 數量（預設：30）。選填進階設定。 | INT | 否 | 1 至 1000 |
| `abc_top_p` | 樂譜階段的核取樣機率（預設：0.9）。選填進階設定。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `abc_repetition_penalty` | 樂譜階段套用的重複懲罰（預設：1.005）。選填進階設定。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `abc_penalty_window` | 樂譜階段中檢查重複的最近 token 數量（預設：100）。設為 0 可停用懲罰。選填進階設定。 | INT | 否 | 0 至 100 |
| `loop_depth` | 每個生成 token 通過語言模型共享層的次數（預設：2）。選填進階設定。 | INT | 否 | 1 至 20 |

### 生成計畫輸入

當 `plan_mode` 設為 `generate` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | 計畫階段的取樣溫度（預設：1.0）。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `plan_top_k` | 計畫階段保留的最高機率 token 數量（預設：30）。 | INT | 否 | 1 至 1000 |
| `plan_top_p` | 計畫階段的核取樣機率（預設：0.9）。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `plan_repetition_penalty` | 計畫階段套用的重複懲罰（預設：1.0）。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `plan_penalty_window` | 計畫階段中檢查重複的最近 token 數量（預設：0）。設為 0 可停用懲罰。 | INT | 否 | 0 至 100 |

### 使用提供計畫輸入

當 `plan_mode` 設為 `use supplied plan` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan` | 要使用的 YAML 計畫。撰寫一份，或連接 ACE Music Flash Generate ABC 的 `plan` 輸出。若留空，模型會改為撰寫計畫。無論計畫是提供或生成的，`duration` 輸入都會取代計畫中任何 `duration:` 行（預設：空）。 | STRING | 否 | 多行文字 |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `CONDITIONING` | 持有模型所生成音樂 token 的音訊條件。 | CONDITIONING |
| `seconds` | 生成音樂的長度，以秒為單位，根據生成的音訊碼數量計算。 | FLOAT |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/zh-TW.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
