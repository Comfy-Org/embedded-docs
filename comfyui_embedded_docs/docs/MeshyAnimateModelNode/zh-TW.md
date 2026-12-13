# Meshy：動畫模型

此節點使用 Meshy 服務對先前已綁定的 3D 角色套用資料庫中的動畫動作或 Video to Motion 片段。它接收來自先前綁定操作的工作 ID，以及從資料庫中選擇動畫的動作 ID 或來自 Meshy：影片轉動作節點的工作 ID，然後以 GLB 和 FBX 兩種檔案格式回傳帶動畫的模型。

## 輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `rig_task_id` | 來自先前已完成之 Meshy 角色綁定操作的唯一任務 ID。 | MESHY_RIGGED_TASK_ID, STRING | 是 | N/A |
| `action_id` | 要套用的動畫動作 ID 編號。請前往 https://docs.meshy.ai/en/api/animation-library 查看可用值清單。僅在 `motion_task_id` 為空時使用。（預設值：0） | INT | 否 | 0 至 1264 |
| `motion_task_id` | 來自 Video to Motion 片段的工作 ID，用來代替 `action_id` 播放。綁定必須為雙足（biped）。 | MESHY_MOTION_TASK_ID, STRING | 否 | - |

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `模型檔案` | 帶有動畫之模型的字串識別碼。此輸出僅為向後相容性而提供。 | STRING |
| `GLB` | GLB 格式的動畫 3D 模型檔案。 | FILE3DGLB |
| `FBX` | FBX 格式的動畫 3D 模型檔案。 | FILE3DFBX |

**注意：** 透過 `motion_task_id` 選擇的片段可能不傳回 FBX 檔案；此時 `FBX` 輸出為空，僅傳回 GLB。

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyAnimateModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `7eca28b2c6b8aed95f7aeacdd73abc2c880599d5986eb5a73dbd4bca5fea5682`
