# ACE Music Flash Generate ABC

根據 caption 與歌詞，由 ACE Music v1 Flash 語言模型建立 ABC 記譜法的歌曲樂譜，以及描述編曲的 YAML 計畫。兩個輸出都會以可編輯文字回傳，因此您可以在進行任何渲染前閱讀、修正或改寫它們，且兩者都能連接到 ACE Music Flash Generate Music 節點。

## 輸入

選擇 `plan_mode` 會決定計畫是由此處的模型撰寫，或取自您提供的文字。

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML 計畫的產生方式：`generate` 會要求語言模型撰寫計畫，`use supplied plan` 則採用您撰寫或連接的計畫。 | DYNAMIC_COMBO | 否 | `"generate"`<br>`"use supplied plan"` |
| `clip` | 用於將 caption 與歌詞分詞，並解碼生成樂譜與計畫的 ACE Music Flash CLIP 模型。 | CLIP | 是 | 不適用 |
| `caption` | 要撰寫的音樂描述，例如曲風、情緒、樂器與節奏。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `lyrics` | 要譜上音樂的歌詞。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `duration` | 歌曲長度，單位為秒（預設：30）。 | FLOAT | 是 | 0.08 至 600（步進值：0.04） |
| `seed` | 控制生成的隨機種子（預設：0）。 | INT | 是 | 0 至 18446744073709551615 |
| `max_abc_tokens` | 生成的 ABC 樂譜中 token 的最大數量（預設：8192）。進階設定。 | INT | 是 | 1 至 8192 |
| `abc_temperature` | 樂譜階段的取樣溫度。較低的值會產生更可預測的樂譜（預設：0.7）。選用進階設定。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `abc_top_k` | 樂譜階段保留的最高機率 token 數量（預設：30）。選用進階設定。 | INT | 否 | 1 至 1000 |
| `abc_top_p` | 樂譜階段的核取樣機率（預設：0.9）。選用進階設定。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `abc_repetition_penalty` | 樂譜階段套用的重複懲罰（預設：1.005）。選用進階設定。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `abc_penalty_window` | 樂譜階段檢查重複的最近 token 數量（預設：100）。設為 0 可停用懲罰。選用進階設定。 | INT | 否 | 0 至 100 |
| `loop_depth` | 每個生成的 token 通過語言模型共享層的次數（預設：2）。選用進階設定。 | INT | 否 | 1 至 20 |

### 產生計畫輸入

當 `plan_mode` 設為 `generate` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | 計畫階段的取樣溫度（預設：1.0）。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `plan_top_k` | 計畫階段保留的最高機率 token 數量（預設：30）。 | INT | 否 | 1 至 1000 |
| `plan_top_p` | 計畫階段的核取樣機率（預設：0.9）。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `plan_repetition_penalty` | 計畫階段套用的重複懲罰（預設：1.0）。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `plan_penalty_window` | 計畫階段檢查重複的最近 token 數量（預設：0）。設為 0 可停用懲罰。 | INT | 否 | 0 至 100 |

### 使用提供計畫輸入

當 `plan_mode` 設為 `use supplied plan` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan` | 要使用的 YAML 計畫。撰寫計畫、連接此節點的 `plan` 輸出，或留空（預設：空）。 | STRING | 否 | 多行文字 |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `abc` | 以 ABC 記譜法生成的樂譜。可編輯它，或將其連接到 ACE Music Flash Generate Music 的 `abc` 輸入。 | STRING |
| `plan` | 由語言模型產生的 YAML 計畫，已移除開頭的思考區塊。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/zh-TW.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
