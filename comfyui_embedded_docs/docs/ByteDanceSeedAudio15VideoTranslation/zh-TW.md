# ByteDance Seed Audio 1.5 Video Translation

此節點可使用 ByteDance Seed Audio 1.5 將影片中的語音翻譯成另一種語言，同時保留說話者的聲音、背景音樂與音效。節點會回傳配音後的影片、其新的音軌，以及目標語言與原始語言的字幕。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `video` | 要配音的影片，長度為 4 秒至 6 分鐘，且須包含可聽見的語音。大於 1920x1080 的影片會被縮小，輸出影片會維持該尺寸。 | VIDEO | 是 | 4 秒至 6 分鐘 |
| `target_language` | 要將語音配音成的語言。（預設：`"English"`） | COMBO | 是 | 30 種語言 |
| `translation` | 翻譯的產生方式：`"auto"` 為機器翻譯，`"glossary"` 用於強制套用固定譯法，`"custom subtitles"` 則由您自行提供台詞。 | DYNAMIC_COMBO | 是 | `"auto"`<br>`"glossary"`<br>`"custom subtitles"` |
| `dialogue_enhancement` | 提高配音語音相對於背景音樂的音量。（預設：`"off"`） | COMBO | 是 | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |
| `seed` | 種子碼控制節點是否應重新執行；無論種子碼為何，結果皆不具確定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### 「glossary」輸入

當 `translation` 設為 `"glossary"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `glossary` | 固定譯法，每行一組 `source = target`，最多 20 行。（預設：`ComfyUI = ComfyUI`） | STRING | 是 | 最多 20 行 |

### 「custom subtitles」輸入

當 `translation` 設為 `"custom subtitles"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `subtitles` | 目標語言的 SRT 字幕，會逐字說出，而非使用機器翻譯。每段字幕最多可長達 15 秒。 | STRING | 是 | SRT 字幕，每段最多 15 秒 |

**限制條件：**

* 影片長度必須介於 4 秒至 6 分鐘之間、包含可聽見的語音，且實際上須為 1920x1080 或更小：較大的影片會在上傳前被縮小，結果會維持該較小的尺寸。
* 每行詞彙表必須形如 `source = target`；缺少來源或目標的行會引發錯誤，超過 20 行則會被拒絕。
* 自訂字幕必須為非空的 SRT 文字，且每段字幕最多可長達 15 秒。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `VIDEO` | 配音後的影片，說話者的語音已翻譯，且嘴型保持同步。 | VIDEO |
| `AUDIO` | 單獨的新音軌，包含背景音樂與音效。 | AUDIO |
| `subtitles` | 配音的字幕，為目標語言。 | STRING |
| `source_subtitles` | 原始語音的字幕。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoTranslation/zh-TW.md)

---
**Source fingerprint (SHA-256):** `81084363fcb31e3509d5071a409901df974cc07ea21457b827dc6fd1c32b9322`
