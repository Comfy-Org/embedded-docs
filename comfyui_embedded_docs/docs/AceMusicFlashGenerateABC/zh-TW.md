# ACE Music Flash Generate ABC

根據描述與歌詞，使用 ACE Music v1 Flash 語言模型建立 ABC 記譜法的歌曲樂譜，以及描述編曲的 YAML 計劃。這兩個輸出會以可編輯文字回傳，因此你可以在進行任何渲染之前閱讀、修正或改寫它們，且兩者都可以連接到 ACE Music Flash Generate Music 節點。

## 輸入

選擇 `plan_mode` 會決定計劃是由此處的模型撰寫，或是採用你提供的文字。

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML 計劃的產生方式：`generate` 要求語言模型撰寫計劃，`use supplied plan` 則採用你撰寫或連接的計劃。 | DYNAMIC_COMBO | 否 | `"generate"`<br>`"use supplied plan"` |
| `clip` | ACE Music Flash CLIP 模型，會對描述與歌詞進行標記化，並解碼生成的樂譜與計劃。 | CLIP | 是 | 不適用 |
| `caption` | 要創作之音樂的描述，例如曲風、情緒、樂器與速度。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `lyrics` | 要譜曲的歌詞。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `duration` | 歌曲長度，單位為秒（預設：30）。 | FLOAT | 是 | 0.08 至 600（步進值：0.04） |
| `seed` | 控制生成的隨機種子（預設：0）。 | INT | 是 | 0 至 18446744073709551615 |
| `max_abc_tokens` | 生成的 ABC 樂譜中最大 token 數量（預設：8192）。進階設定。 | INT | 是 | 1 至 8192 |
| `abc_temperature` | 樂譜階段的取樣溫度。較低數值會產生較可預測的樂譜（預設：0.7）。選填進階設定。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `abc_top_k` | 樂譜階段保留的最高機率 token 數量（預設：30）。選填進階設定。 | INT | 否 | 1 至 1000 |
| `abc_top_p` | 樂譜階段的核取樣機率（預設：0.9）。選填進階設定。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `abc_repetition_penalty` | 樂譜階段套用的重複懲罰（預設：1.005）。選填進階設定。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `abc_penalty_window` | 樂譜階段中檢查重複的最近 token 數量（預設：100）。設為 0 會停用懲罰。選填進階設定。 | INT | 否 | 0 至 100 |
| `loop_depth` | 每個生成 token 通過語言模型共享層的次數（預設：2）。選填進階設定。 | INT | 否 | 1 至 20 |

### 生成計劃輸入

當 `plan_mode` 設為 `generate` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | 計劃階段的取樣溫度（預設：1.0）。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `plan_top_k` | 計劃階段保留的最高機率 token 數量（預設：30）。 | INT | 否 | 1 至 1000 |
| `plan_top_p` | 計劃階段的核取樣機率（預設：0.9）。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `plan_repetition_penalty` | 計劃階段套用的重複懲罰（預設：1.0）。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `plan_penalty_window` | 計劃階段中檢查重複的最近 token 數量（預設：0）。設為 0 會停用懲罰。 | INT | 否 | 0 至 100 |

### 使用提供計劃輸入

當 `plan_mode` 設為 `use supplied plan` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan` | 要使用的 YAML 計劃。請撰寫一份，或連接另一個 ACE Music Flash Generate ABC 節點的 `plan` 輸出，因為連接此節點自身的輸出會造成相依循環。若保留空白，模型會改為撰寫計劃。`duration` 輸入會取代計劃中任何寫入的 `duration:` 行（預設：空白）。 | STRING | 否 | 多行文字 |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `abc` | 以 ABC 記譜法生成的樂譜。可編輯它，或將其連接到 ACE Music Flash Generate Music 的 `abc` 輸入。 | STRING |
| `plan` | 用於歌曲的計劃。在 `generate` 模式下由語言模型撰寫；在 `use supplied plan` 模式下則是你提供的計劃，其 `duration:` 行會設為此節點的 `duration`。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/zh-TW.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
