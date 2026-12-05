# Google Gemini Text to Speech

Google Gemini Text to Speech 透過 Google 的 Gemini 3.8 TTS 模型，將書寫文字轉換為口語音訊。文字會逐字朗讀，最多 5,000 個字元，而 `<laugh>`、`<sigh>` 或 `<short pause>` 等行內標籤會以聲音方式呈現。呈現方式透過 `style` 個別設定，語音則從依原生口音列出語音的語言群組中挑選。此節點回傳單一音訊檔案。

## 輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `model` | Gemini 文字轉語音模型。Flash-Lite 速度更快、成本更低，但可能會漏掉較長中文或日文文字的結尾，並誤讀較長的數字清單。（預設：`"gemini-3.8-flash-tts"`） | COMBO | 是 | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | 要朗讀的文字，會逐字讀出。`<laugh>`、`<sigh>` 或 `<short pause>` 等標籤會以聲音方式呈現，而像 "cheerfully" 這樣的指示會被直接唸出來，因此請將指示放在 `style` 中。（預設："Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time."） | STRING | 是 | 1 至 5000 個字元 |
| `language` | 依原生口音將語音分組。選擇一個群組後，會顯示 `voice` 選擇器，列出以該語言錄製的語音。（預設：`"English (US)"`） | DYNAMIC_COMBO | 是 | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | 台詞的呈現方式，例如 "warm and calm" 或 "whispering"。留空則使用語音的自然呈現方式。（預設：空） | STRING | 否 | 任意文字 |
| `seed` | 種子控制節點是否應重新執行；無論種子為何，結果都不具確定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### 語音輸入

選擇上方的語言群組後會開啟一個選擇器：

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `voice` | 用於該段台詞的語音，列出時會附上性別與一個詞的語氣描述，例如 `Kore (female, firm)`。任何語音都能朗讀其他語言，因此 English (US) 語音朗讀中文時仍會保留其口音。（English (US) 的預設：`"Kore (female, firm)"`） | COMBO | 是 | 所選群組的每個語音 |

**注意：** 每個語言群組各自列出其語音，從 Amharic 的 2 個到 English (US) 的超過 300 個；選擇器會顯示您所選的群組，完整集合共 2,150 個語音。`text` 輸入不得為空，超過 5,000 個字元的文字會被拒絕。

**注意：** `text` 內的標籤會以聲音方式呈現，但其他所有內容都會被唸出，包括看起來像指示的詞語。風格詞彙應放在 `style` 中，它會作為呈現指示傳遞給模型，並在傳送前被移除。

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `audio` | 生成的語音，為音訊檔案。 | AUDIO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/zh-TW.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
