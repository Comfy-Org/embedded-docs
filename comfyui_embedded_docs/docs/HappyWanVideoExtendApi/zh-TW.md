# HappyWan Video Extend

此節點使用 HappyWan 模型將影片向前或向後延伸。連接該片段並描述接下來會發生什麼，或之前發生了什麼，節點僅回傳新產生的部分。使用 Concatenate Video 節點將原始片段與新部分連接，以獲得一段更長的影片。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `model` | 要使用的 HappyWan 模型變體。`happywan-prime` 是保真度較高的變體，且價格較高。 | DYNAMIC_COMBO | 是 | `"happywan"`<br>`"happywan-prime"` |

### happywan 與 happywan-prime 輸入

兩個模型變體皆提供相同的參數集。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `video` | 要延伸的影片。請將提示詞撰寫為此片段的延續。 | VIDEO | 是 | 2 至 45 秒、24 至 60 fps、每邊 240 至 4096 像素、最多 8:1、H.264 MP4 編碼後最大 100 MB |
| `prompt` | 描述影片之後會發生什麼。若要向後延伸，請描述其之前發生什麼，例如「在此片段之前，……」。可留空。 | STRING | 是 | 最多 25000 個字元 |
| `resolution` | 輸出解析度。（預設：`"720P"`） | COMBO | 是 | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `duration` | 新部分的時長，以秒為單位。使用 `"auto"` 時，模型會選擇長度，最多 45 秒。（預設：`"5"`） | COMBO | 是 | `"auto"`<br>`"2"` 至 `"45"`（整數秒） |
| `audio` | 輸出影片是否包含音軌。（預設：true） | BOOLEAN | 是 | true<br>false |
| `seed` | `seed` 控制節點是否應重新執行；無論 `seed` 為何，結果皆非確定性。（預設：42） | INT | 是 | 0 至 2147483647 |
| `watermark` | 是否在結果中加入 AI 生成浮水印。進階選項。（預設：false） | BOOLEAN | 是 | true<br>false |

**限制：**

- 輸入影片長度必須為 2 至 45 秒、24 至 60 fps、每邊 240 至 4096 像素，且任一方向最多 8:1。節點會在上傳前將其重新編碼為 H.264 MP4，且該編碼副本必須低於 100 MB，因此低於 100 MB 的來源檔案仍可能被拒絕。
- 輸出僅包含新部分；不包含來源影片。使用 Concatenate Video 將兩者連接。
- 輸出會保留輸入影片的長寬比，其時長為您所選的 `duration`。

## 輸出

| 輸出名 | 描述 | 資料類型 |
| --- | --- | --- |
| `video` | 新產生的延續片段。不包含輸入影片。 | VIDEO |
| `last_frame` | 延續片段的最後一幀，可作為下一個鏡頭的第一幀。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/zh-TW.md)

---
**Source fingerprint (SHA-256):** `6e5708278abcb05759019201abc7a8118f88d883ba263701dd764db82a9216d8`
