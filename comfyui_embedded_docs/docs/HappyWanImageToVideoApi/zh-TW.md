# HappyWan 圖像轉影片

此節點使用 HappyWan 模型，從第一幀、最後一幀或兩者產生影片。請至少連接這兩個影格之一，並描述您想要的動作；節點會將請求傳送至 Wan API，並回傳完成後的影片及其最後一幀，讓您可以從影片結束處接續更多鏡頭。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `模型` | 要使用的 HappyWan 模型變體。`happywan-prime` 是更高保真度的變體，價格也較高。 | DYNAMIC_COMBO | 是 | `"happywan"`<br>`"happywan-prime"` |

### happywan 與 happywan-prime 輸入

兩個模型變體除了 `resolution` 之外，皆提供相同的參數集：`happywan-prime` 還提供 `"4K"` 與 `"4K HDR"`，且 `"4K HDR"` 會渲染 HDR 輸出。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `first_frame` | 影片開始的影格。連接 `first_frame`、`last_frame` 或兩者；兩者都未連接時，節點會失敗。 | IMAGE | 否 | 單張圖片，每邊 240 至 8000 像素，長寬比最高 8:1 |
| `last_frame` | 影片結束的影格。連接 `first_frame`、`last_frame` 或兩者。 | IMAGE | 否 | 單張圖片，每邊 240 至 8000 像素，長寬比最高 8:1 |
| `prompt` | 描述動作與場景。可留空。 | STRING | 是 | 最多 25000 個字元 |
| `resolution` | 輸出解析度。（預設：`"720P"`） | COMBO | 是 | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | 輸出長寬比。使用 `"adaptive"` 時，輸出會維持第一幀的形狀，或於僅連接最後一幀時維持最後一幀的形狀；其他值會裁切影格。 | COMBO | 是 | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | 輸出時長（秒）。使用 `"auto"` 時，模型會選擇長度，最長可達 45 秒。（預設：`"5"`） | COMBO | 是 | `"auto"`<br>`"2"` 至 `"45"`（整數秒） |
| `audio` | 輸出影片是否包含音軌。（預設：true） | BOOLEAN | 是 | true<br>false |
| `seed` | 種子碼控制節點是否應重新執行；無論種子碼為何，結果都是非確定性的。（預設：42） | INT | 是 | 0 至 2147483647 |
| `watermark` | 是否在結果中加入 AI 產生的浮水印。進階選項。（預設：false） | BOOLEAN | 是 | true<br>false |

**限制條件：**

- 至少必須連接 `first_frame` 與 `last_frame` 其中之一，否則節點會引發錯誤。
- 每個連接的影格都必須是單張圖片，而非批次；每邊必須為 240 至 8000 像素，且任一方向的長寬比不得超過 8:1。
- 將 `ratio` 設為 `"adaptive"` 時，輸出會採用所連接影格的形狀。任何其他值都會將影格裁切成該比例。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `video` | 產生的影片。啟用 `audio` 時會包含音軌。 | VIDEO |
| `最後影格` | 所產生影片的最後一幀，可用作下一個鏡頭的第一幀。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/zh-TW.md)

---
**Source fingerprint (SHA-256):** `23527e4ff2e46ecbc7bdb0d8bb25980d9b3806691bcf2c08998b0eec0e13b7bc`
