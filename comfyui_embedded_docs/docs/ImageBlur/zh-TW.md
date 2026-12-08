# 影像模糊

`ImageBlur` 節點對圖像或遮罩應用高斯模糊，可柔化邊緣、減少細節與雜訊。透過參數可控制模糊的強度與擴散範圍。

## 輸入

| 欄位 | 說明 | 資料類型 |
| --- | --- | --- |
| `影像` | 要進行模糊處理的輸入圖像或遮罩。這是模糊效果的主要作用對象。 | IMAGE 或 MASK |
| `模糊半徑` | 決定模糊效果的半徑。數值越大，模糊效果越明顯。 | `INT` |
| `標準差` | 控制模糊的擴散範圍。sigma 值越高，表示模糊會影響每個像素周圍更廣的區域。 | `FLOAT` |

## 輸出

| 欄位 | 說明 | 資料類型 |
| --- | --- | --- |
| `影像` | 輸出為輸入圖像或遮罩的模糊版本，模糊程度由輸入參數決定。 | IMAGE 或 MASK |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageBlur/zh-TW.md)

---
**Source fingerprint (SHA-256):** `10415f25386ded63e5e2afb24c36ee4960e305ab450c8bba1b7af040ed7736cd`
