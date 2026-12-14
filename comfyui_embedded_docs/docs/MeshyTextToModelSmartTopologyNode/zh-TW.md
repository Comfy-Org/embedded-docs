# Meshy：文字轉模型（智慧拓撲）

此節點會依據文字提示詞，以指定的面數生成可直接用於遊戲的網格：使用 Meshy T2.5 時生成三角形，使用 Meshy T3 Preview 時則可生成四邊形或三角形。其拓撲是直接以所要求的 polycount 建構而成，而非在生成後再進行減面，因此結果可直接用於遊戲引擎，無須另外執行重拓撲流程。四邊形會保留在 FBX 輸出中；GLB 則會被三角化。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `模型` | 模型選擇器。`"meshy-t2.5"` 會建構三角形網格；`"meshy-t3-preview"` 會建構四邊形或三角形。選取模型後，下方會顯示其對應的輸入。 | DYNAMIC_COMBO | 是 | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `提示詞` | 要生成的 3D 模型的文字描述。 | STRING | 是 | 1 至 800 個字元 |
| `目標多邊形數` | 生成網格的面數約略值。預設：15000。 | INT | 是 | 100 至 30000 |
| `姿勢模式` | 生成角色的姿勢。空字串代表不指定特定姿勢。此為進階設定。預設：`""`（空字串）。 | COMBO | 是 | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `種子` | 種子決定節點是否應重新執行；無論種子為何，結果皆為非決定性。預設：42。 | INT | 是 | 0 至 2147483647 |

### meshy-t3-preview 輸入

當 `model` 設為 `"meshy-t3-preview"` 時可用。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `topology` | 生成網格的拓撲。四邊形會保留在 FBX 輸出中；GLB 則會被三角化。使用 `"quad"` 時，`target_polycount` 限制為 100 至 15,000。預設：`"quad"`。 | COMBO | 是 | `"quad"`<br>`"triangle"` |

**限制條件：**

* 提示詞長度必須介於 1 至 800 個字元。
* `target_polycount` 是網格建構時所依據的面數，而非生成後才套用的上限。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `Meshy 任務 ID` | Meshy API 任務的唯一識別碼。 | MESHY_TASK_ID, STRING |
| `GLB` | 以 GLB 格式生成的 3D 模型。 | FILE3DGLB |
| `FBX` | 以 FBX 格式生成的 3D 模型。 | FILE3DFBX |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
