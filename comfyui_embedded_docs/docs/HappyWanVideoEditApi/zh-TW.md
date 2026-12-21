# HappyWan 影片編輯

此節點使用 HappyWan 模型，透過文字指令編輯既有影片。連接要編輯的影片並描述變更內容；參考影像、影片與音訊可作為額外上下文附加，並在提示詞中以 `@Image1`、`@Video2` 與 `@Audio1` 參照。輸出會保留輸入影片的長度與形狀。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `模型` | 要使用的 HappyWan 模型變體。`happywan-prime` 是保真度較高的變體，價格也較高。 | DYNAMIC_COMBO | 是 | `"happywan"`<br>`"happywan-prime"` |

### happywan 與 happywan-prime 輸入

兩個模型變體除了 `resolution` 之外，提供相同的參數集：`happywan-prime` 另外提供 `"4K"` 與 `"4K HDR"`，且 `"4K HDR"` 會輸出 HDR 影像。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `video` | 要編輯的影片。 | VIDEO | 是 | 2 至 45 秒、24 至 60 fps、每邊 240 至 4096 px、最大 8:1、H.264 MP4 編碼後最大 200 MB |
| `prompt` | 描述編輯內容。被編輯的影片為 `@Video1`；其他連接的媒體請以 `@Image1`、`@Video2`、`@Audio1` 參照。可以留空。 | STRING | 是 | 最多 25000 個字元 |
| `resolution` | 輸出解析度。（預設：`"720P"`） | COMBO | 是 | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `audio` | 輸出影片是否包含音軌。（預設：true） | BOOLEAN | 是 | true<br>false |
| `seed` | 種子控制節點是否應重新執行；無論種子為何，結果皆非確定性。（預設：42） | INT | 是 | 0 至 2147483647 |
| `watermark` | 是否在結果中加入 AI 產生的浮水印。進階選項。（預設：false） | BOOLEAN | 是 | true<br>false |

### 參考輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `reference_images` | 可擴充插槽：最多連接 50 張參考影像。參考依輸入順序編號為 image1 至 image50。 | IMAGE | 否 | 0 至 50 張影像 |
| `reference_videos` | 可擴充插槽：最多連接 9 部額外參考影片。由於被編輯的影片使用 `@Video1` 標籤，這些影片編號為 video2 至 video10。 | VIDEO | 否 | 0 至 9 部影片 |
| `reference_audios` | 可擴充插槽：最多連接 10 段參考音訊。參考依輸入順序編號為 audio1 至 audio10。 | AUDIO | 否 | 0 至 10 段音訊 |

**限制：**

- 被編輯的影片在提示詞中一律為 `@Video1`，而額外參考影片從 `@Video2` 開始。
- 每張參考影像必須恰好包含一張影像（不能是批次）、至少 240×240 像素，且任一方向的比例不得比 8:1 更極端。
- 每部參考影片長度必須為 2 至 45 秒、24 至 60 fps、每邊 240 至 4096 像素，且任一方向比例不得超過 8:1。節點會在上傳前將其重新編碼為 H.264 MP4，而該編碼副本必須低於 200 MB，因此原始檔案即使低於 200 MB 仍可能被拒絕。被編輯影片與所有參考影片的合計時長不得超過 45 秒。不接受 HDR 影片（HDR 或 HDR PQ）；請連接 SDR 影片。
- 每段參考音訊必須長 2 至 45 秒，且所有參考音訊的合計時長不得超過 45 秒。
- 輸出會使用輸入影片的長寬比與時長；沒有可變更這兩者的設定。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `video` | 編輯後的影片，長度與形狀與輸入相同。 | VIDEO |
| `最後一幀` | 編輯後影片的最後一格，可用作下一個鏡頭的第一格。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/zh-TW.md)

---
**Source fingerprint (SHA-256):** `1ed4e3b6e138d05d63977008a19964f2496dcadfc44304d17b3f5d5203426b37`
