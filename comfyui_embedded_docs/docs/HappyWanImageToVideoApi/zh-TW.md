# HappyWan Image to Video

此節點使用 HappyWan 模型，從第一幀、最後一幀或同時兩者生成影片。連接兩個幀中的至少一個，並描述您想要的動作；節點會將請求傳送至 Wan API，並回傳完成的影片片段及其最後一幀，讓您可以從影片結束的位置繼續串接後續鏡頭。

## 輸入

### 通用輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `model` | 要使用的 HappyWan 模型變體。`happywan-prime` 是保真度更高的變體，價格也較高。 | DYNAMIC_COMBO | 是 | `"happywan"`<br>`"happywan-prime"` |

### happywan 與 happywan-prime 輸入

兩種模型變體都提供相同的參數集。

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `first_frame` | 影片起始的幀。連接 `first_frame`、`last_frame` 或兩者；兩者皆未連接時節點會失敗。 | IMAGE | 否 | 單張圖片，至少 240×240 px，長寬比最高 8:1 |
| `last_frame` | 影片結束的幀。連接 `first_frame`、`last_frame` 或兩者。 | IMAGE | 否 | 單張圖片，至少 240×240 px，長寬比最高 8:1 |
| `prompt` | 描述動作與場景。可以留空。 | STRING | 是 | 最多 25000 個字元 |
| `resolution` | 輸出解析度。（預設：`"720P"`） | COMBO | 是 | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `ratio` | 輸出長寬比。設為 `"adaptive"` 時，輸出會保持第一幀的形狀；若僅連接最後一幀，則保持該最後一幀的形狀。其他值會裁切該幀。 | COMBO | 是 | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | 輸出時長（秒）。設為 `"auto"` 時，模型會自行選擇長度，最長可達 45 秒。（預設：`"5"`） | COMBO | 是 | `"auto"`<br>`"2"` 至 `"45"`（整數秒） |
| `audio` | 輸出影片是否包含音軌。（預設：true） | BOOLEAN | 是 | true<br>false |
| `seed` | 種子控制節點是否應重新執行；無論種子為何，結果都是非確定性的。（預設：42） | INT | 是 | 0 至 2147483647 |
| `watermark` | 是否在結果中加入 AI 生成的浮水印。進階選項。（預設：false） | BOOLEAN | 是 | true<br>false |

**限制條件：**

- `first_frame` 與 `last_frame` 至少要連接其中一個，否則節點會引發錯誤。
- 每個已連接的幀都必須是單張圖片（不能是批次）、至少 240×240 像素，且任一方向的長寬比不得超過 8:1。
- 當 `ratio` 設為 `"adaptive"` 時，輸出會採用已連接幀的形狀。其他任何值都會將該幀裁切為該比例。

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
| --- | --- | --- |
| `video` | 生成的影片。啟用 `audio` 時會包含音軌。 | VIDEO |
| `last_frame` | 生成影片的最後一幀，可作為後續鏡頭的第一幀使用。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/zh-TW.md)

---
**Source fingerprint (SHA-256):** `928c14867756775354005e942ef7a21d1cec54b1d9d93faf068dc614eaedd354`
