# Meshy：影片轉動作

Meshy: Video to Motion 節點會使用 Meshy API，將單人影片轉換成動作片段，供 Meshy: Animate Model 節點套用到 3D 角色上。

## 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `影片` | 要轉換成動作片段的單人影片。拍攝時請讓單人全身入鏡。 | VIDEO | 是 | 2 至 60 秒 |

**注意：** 影片長度必須為 2 至 60 秒，且每邊像素須介於 300 至 4096 之間；否則節點會引發錯誤。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `motion_task_id` | 所產生動作片段的任務 ID，供 Meshy: Animate Model 節點使用。 | MESHY_MOTION_TASK_ID、STRING |
| `GLB` | 以 GLB 檔案形式呈現的動作片段。 | FILE3DGLB |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyVideoToMotionNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `a4a464aec6f834e4b06eb21a5d266f09b5b46264d54efcf6ae417607da54802f`
