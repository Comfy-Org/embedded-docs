# 正則表達式提取

RegexExtract 節點使用正規表示式在文字中搜尋模式。它可以尋找第一個相符結果、所有相符結果、相符結果中的特定群組，或多個相符結果中的所有群組。此節點支援多種正規表示式旗標，用於控制大小寫敏感性、多行比對與 dotall 行為。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `字串` | 用於搜尋模式的輸入文字 | STRING | 是 | - |
| `正則表達式模式` | 要搜尋的正規表示式模式 | STRING | 是 | - |
| `模式` | 擷取模式決定會傳回相符結果的哪些部分（預設："First Match"） | COMBO | 是 | "First Match"<br>"All Matches"<br>"First Group"<br>"All Groups" |
| `忽略大小寫` | 比對時是否忽略大小寫（預設：True） | BOOLEAN | 否 | - |
| `多行模式` | 是否將字串視為多行（預設：False） | BOOLEAN | 否 | - |
| `點號匹配所有` | 點號（.）是否匹配換行符號（預設：False） | BOOLEAN | 否 | - |
| `群組索引` | 使用群組模式時要擷取的擷取群組索引（預設：1） | INT | 否 | 0-100 |

**注意：** 使用 "First Group" 或 "All Groups" 模式時，`group_index` 參數會指定要擷取的擷取群組。群組 0 代表整個相符結果，而群組 1+ 代表正規表示式模式中編號的擷取群組。在 "All Groups" 模式下，沒有擷取群組的相符結果會被略過，因此模式不含擷取群組時，群組 0 不會傳回任何項目。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `output` | 根據所選模式與參數擷取出的文字 | STRING |
| `相符項` | 每個擷取出的值組成的清單，每個相符結果一項；在群組模式下，則是每個所選擷取群組一項。在 "All Matches" 模式下，如果模式包含擷取群組，每個項目是該相符結果的第一個擷取群組，而不是完整相符結果。在 "All Groups" 模式下，沒有擷取群組的相符結果會被略過，因此不含擷取群組的模式即使 `group_index` 為 0 也會傳回空清單。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RegexExtract/zh-TW.md)

---
**Source fingerprint (SHA-256):** `f2227f2dba0f418bddf5d15460661e84ec5e0d70face892b5bc3dcaee2c090a1`
