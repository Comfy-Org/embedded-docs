# Google Gemini Text to Dialog

Google Gemini Text to Dialog 會使用 Google 的 Gemini 3.8 TTS 模型，將雙人腳本轉換成單一的對話音軌。`text` 的每一行代表一個輪次，以 `Name: text` 的形式撰寫，並在下方設定說話者名稱；若在名稱後的括號中指定風格，則會在該行覆寫該說話者的風格。兩位說話者各自擁有專屬語音，可從依母語口音列出語音的语言分組中挑選。此節點會回傳一個包含整段對話的音訊檔案。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `model` | Gemini 文字轉語音模型。Flash-Lite 速度更快且成本更低，但可能漏掉較長中文或日文文字的結尾，並且會誤讀冗長的數字列表。（預設：`"gemini-3.8-flash-tts"`） | COMBO | 是 | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | 腳本，每個輪次一行，格式為 `Name: text`，並使用下方兩個說話者名稱。名稱後括號中的風格（例如 `Mara (whispering): text`）僅套用於該行；若某行沒有名稱，則延續上一個輪次。（預設：包含 Speaker 1 與 Speaker 2 的兩行範例） | STRING | 是 | 1 至 5000 個字元 |
| `speaker_1_name` | 在 `text` 中標記第一位說話者的名稱。不可為空，且不可包含 `:`、`(` 或 `)`。（預設：`"Speaker 1"`） | STRING | 是 | 長度 1 至 5000 個字元且不含 `:`、`(` 或 `)` 的任意文字 |
| `speaker_1_language` | 依母語口音將第一位說話者的語音分組；選取分組後會顯示 `voice` 選擇器。（預設：`"English (US)"`） | DYNAMIC_COMBO | 是 | 53 個口音分組，例如 `"English (US)"`、`"Chinese (Mandarin)"`、`"Spanish (Spain)"` |
| `speaker_1_style` | 套用於第一位說話者每一行的風格，除非該行自行設定風格。留空則使用語音的自然表現。（預設：空） | STRING | 否 | 任意文字 |
| `speaker_2_name` | 在 `text` 中標記第二位說話者的名稱。必須與 `speaker_1_name` 不同、不可為空，且不可包含 `:`、`(` 或 `)`。（預設：`"Speaker 2"`） | STRING | 是 | 長度 1 至 5000 個字元且不含 `:`、`(` 或 `)` 的任意文字 |
| `speaker_2_language` | 依母語口音將第二位說話者的語音分組；選取分組後會顯示 `voice` 選擇器。（預設：`"English (US)"`） | DYNAMIC_COMBO | 是 | 53 個口音分組，例如 `"English (US)"`、`"Chinese (Mandarin)"`、`"Spanish (Spain)"` |
| `speaker_2_style` | 套用於第二位說話者每一行的風格，除非該行自行設定風格。留空則使用語音的自然表現。（預設：空） | STRING | 否 | 任意文字 |
| `seed` | 種子控制節點是否應重新執行；無論種子為何，結果皆不具確定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### 語音輸入

每位說話者的語言分組會開啟一個選擇器：

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `voice` | 該說話者使用的語音，列出時會附上性別與一個詞的語氣描述，例如 `Charon (male, informative)`。任何語音都能朗讀其他語言，因此分組僅決定該語音錄製時的口音。（預設：第一位說話者為 `"Kore (female, firm)"`，第二位說話者為 `"Charon (male, informative)"`） | COMBO | 是 | 所選分組中的每個語音 |

**注意：** 每個非空行都必須以兩個說話者名稱之一開頭，或完全不含名稱以延續上一個輪次；若腳本一開始就沒有名稱，則會被拒絕。文字必須在名稱之後包含至少一行內容，超過 5,000 個字元的文字會被拒絕，且兩個名稱必須不同（忽略大小寫）。

**注意：** 逐行風格（例如 `Mara (dry): text`）僅在該行優先於該說話者的 `style` 輸入；沒有括號風格的行則使用該說話者的 `style`。語音與風格屬於說話者而非輪次，因此兩位說話者在整份腳本中都會維持各自的語音。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `audio` | 生成後的對話，以單一音訊檔案呈現。 | AUDIO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToDialog/zh-TW.md)

---
**Source fingerprint (SHA-256):** `172df277fd1b994cc1d5c20a0250b772136622d6c82967cc7ce0467b0c59a0fa`
