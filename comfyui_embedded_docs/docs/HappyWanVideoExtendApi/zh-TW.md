# HappyWan 影片延展

此節點使用 HappyWan 模型將影片向前或向後延伸。連接片段並描述接下來發生的事，或之前發生的事，節點只會回傳新產生的部分。使用 Concatenate Video 節點將原始部分與新部分拼接，即可得到一段更長的片段。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `模型` | 要使用的 HappyWan 模型變體。`happywan-prime` 是保真度較高的變體，價格也較高。 | DYNAMIC_COMBO | 是 | `"happywan"`<br>`"happywan-prime"` |

### happywan 與 happywan-prime 輸入

兩個模型變體除了 `resolution` 之外都提供相同的參數集：`happywan-prime` 另外提供 `"4K"` 與 `"4K HDR"`，且 `"4K HDR"` 會渲染出 HDR 輸出。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `video` | 要延伸的影片。請將提示詞寫成此片段的延續。 | VIDEO | 是 | 2 至 45 秒、24 至 60 fps、每邊 240 至 4096 px、最多 8:1、H.264 MP4 編碼後最大 200 MB |
| `prompt` | 描述影片之後發生的事。若要向後延伸，請描述影片之前發生的事，例如「Before this clip, ...」。可留空。 | STRING | 是 | 最多 25000 個字元 |
| `resolution` | 輸出解析度。（預設：`"720P"`） | COMBO | 是 | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `duration` | 新部分的長度（秒）。使用 `"auto"` 時，模型會自行選擇長度，最長 45 秒。（預設：`"5"`） | COMBO | 是 | `"auto"`<br>`"2"` 至 `"45"`（整數秒） |
| `audio` | 輸出影片是否包含音軌。（預設：true） | BOOLEAN | 是 | true<br>false |
| `seed` | 種子控制節點是否應重新執行；無論種子為何，結果都是非確定性的。（預設：42） | INT | 是 | 0 至 2147483647 |
| `watermark` | 是否在結果中加入 AI 生成浮水印。進階選項。（預設：false） | BOOLEAN | 是 | true<br>false |

**限制條件：**

- 輸入影片長度必須為 2 至 45 秒、24 至 60 fps、每邊 240 至 4096 像素，且任一方向的比例最多 8:1。節點會在上傳前將其重新編碼為 H.264 MP4，而該編碼副本必須維持在 200 MB 以下，因此即使來源檔案小於 200 MB 仍可能被拒絕。不接受 HDR 影片（HDR 或 HDR PQ）；請連接 SDR 影片。
- 輸出僅包含新產生的部分，不包含來源影片。請使用 Concatenate Video 將兩者拼接。
- 輸出會保持輸入影片的長寬比，其長度為您所選的 `duration`。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `video` | 新產生的延續部分。不包含輸入影片。 | VIDEO |
| `最後一幀` | 延續部分的最後一格畫面，可用作下一個鏡頭的第一格畫面。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0b718a4335db41e192ea022a1f248beb4c82e7eac56428ab9be6127aa138923b`
