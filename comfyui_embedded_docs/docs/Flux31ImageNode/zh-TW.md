# FLUX 3.1 Image

FLUX 3.1 Image 使用 Black Forest Labs 的 FLUX 3.1，依提示詞生成影像，或編輯並組合最多 10 張參考影像。已連接的參考影像以 image 1、image 2 等稱之，而來自 Create Bounding Boxes 的邊框則以 `<box_1>`、`<box_2>` 表示。`mode` 輸入可在成本與品質之間取捨，而選用的遮罩可將變更限制在 image 1 的部分區域。

## 輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 要生成的內容，或要進行的編輯。已連接的參考影像以 image 1、image 2 等稱之。（預設值：""） | STRING | 是 | 1 至 32768 個字元 |
| `images` | 參考影像的可增長插槽；總共最多可連接 10 張，使用遮罩時最多 9 張。遮罩與「match image 1」套用於 image 1。 | IMAGE | 否 | 0 至 10 張影像 |
| `mask` | image 1 的白色區域可能會改變，黑色區域則維持原樣。必須與 image 1 的長寬比相同。 | MASK | 否 | - |
| `bounding_boxes` | 選用的邊框，來自 Create Bounding Boxes 節點，用於放置物件或文字。位置相對於輸出畫面，點擊會將物件放在該點，大小約為畫面的 10%。 | ARRAY | 否 | 0 至 32 個邊框 |
| `mode` | `quality` 在文字、大量參考與細節方面表現較好；`fast` 成本較低。（預設值："quality"） | COMBO | 是 | `"fast"`<br>`"quality"` |
| `aspect_ratio` | `auto` 會依提示詞選擇比例，或跟隨單一參考影像；`match image 1` 則保留 image 1 的取景。（預設值："auto"） | COMBO | 是 | `"auto"`<br>`"match image 1"`<br>`"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"7:5"`<br>`"4:3"`<br>`"5:4"`<br>`"1:1"`<br>`"4:5"`<br>`"3:4"`<br>`"5:7"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `resolution` | 輸出尺寸：1K 為 1 百萬像素，1.5K 為 2 百萬像素，2K 為 4 百萬像素，2.5K 為 8 百萬像素，3.5K 為 12 百萬像素，4K 為 16 百萬像素。`match image 1` 會保留 image 1 的尺寸，最高可達 4K。（預設值："2K"） | COMBO | 是 | `"1K"`<br>`"1.5K"`<br>`"2K"`<br>`"2.5K"`<br>`"3.5K"`<br>`"4K"`<br>`"match image 1"` |
| `grounding` | 讓模型上網搜尋事實與參考影像。`auto` 會在提示詞需要時搜尋，`force` 一律搜尋，`off` 則從不搜尋。（預設值："auto"） | COMBO | 是 | `"off"`<br>`"auto"`<br>`"force"` |
| `seed` | 種子控制節點是否應重新執行；無論種子為何，結果皆不具決定性。（預設值：42） | INT | 是 | 0 至 4294967295 |
| `safety_tolerance` | 內容審核容忍度，0 為最嚴格。（預設值：4） | INT | 是 | 0 至 4 |

`safety_tolerance` 是進階輸入，而 `seed` 在介面中包含 Control After Generate 控制項。

參考影像會在請求送出前上傳。單一插槽可承載一批影像，而每一批的每個影格都會計入 10 張影像的上限。

「match image 1」與遮罩都需要連接 image 1。使用「match image 1」時，取景比例最多可達 8:1，且將其用於 `resolution` 時，image 1 至少需為 0.25 百萬像素。

連接遮罩時，最多可連接 9 張影像，將 `aspect_ratio` 保持為 `auto` 或 `match image 1`，讓遮罩具備 image 1 的長寬比，並預期結果面積不超過 image 1 的三倍。

顯示價格取決於 `mode` 與 `resolution`：`fast` 從 1K 的 $0.02145 到 4K 的 $0.1573，`quality` 從 1K 的 $0.0429 到 4K 的 $0.4004。

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `IMAGE` | 生成的影像，從 FLUX 3.1 結果下載。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `bea27cf5504ad071ca9607a92398e7c222541313736cbb33eaa57a3ddaea5553`
