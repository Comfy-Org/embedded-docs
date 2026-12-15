# Meshy：圖片轉模型（智慧拓撲）

此節點會從參考影像生成適合遊戲使用的網格，並達到目標面數：使用 Meshy T2.5 時生成三角形，使用 Meshy T3 Preview 時則生成四邊形或三角形。其拓撲會直接依要求的面數建立，而非事後再進行簡化，因此產生的結果可直接用於遊戲引擎，無需另外執行重拓撲處理。四邊形會保留在 FBX 輸出中；GLB 則會轉為三角形。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `模型` | 模型選擇器。`"meshy-t2.5"` 會建立三角形網格；`"meshy-t3-preview"` 會建立四邊形或三角形。選擇模型後，會顯示其下方的輸入。 | DYNAMIC_COMBO | 是 | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `圖片` | 生成模型所依據的參考影像。 | IMAGE | 是 | - |
| `目標多邊形數` | 生成網格中面數的近似值；搭配 `"meshy-t3-preview"` 與 `"quad"` 使用時，此值代表四邊形的數量，因此結果會以四邊形為主。預設：15000。 | INT | 是 | 100 至 30000（三角形）<br>100 至 15000（四邊形） |
| `是否產生紋理` | 決定是否生成紋理。`"false"` 會略過紋理階段並回傳未貼圖的網格。 | DYNAMIC_COMBO | 是 | `"true"`<br>`"false"` |
| `enable_pbr` | 除基礎色外，另外生成 PBR 貼圖（金屬度、粗糙度、法線）。此輸入僅在 `should_texture` 設為 `"true"` 時可用。預設：`False`。 | BOOLEAN | 否 | - |
| `texture_prompt` | 用於引導貼圖流程的文字提示。最多 800 個字元。不可與 `texture_image` 同時使用。此輸入僅在 `should_texture` 設為 `"true"` 時可用。預設：`""`（空字串）。 | STRING | 否 | 1 至 800 個字元 |
| `texture_image` | 貼圖流程的參考影像。`texture_image` 與 `texture_prompt` 僅可擇一同時使用。此輸入僅在 `should_texture` 設為 `"true"` 時可用。 | IMAGE | 否 | - |
| `texture_resolution` | 紋理解析度。較高的解析度能捕捉更多表面細節。此輸入僅在 `should_texture` 設為 `"true"` 時可用。 | COMBO | 否 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `姿勢模式` | 生成角色的姿勢。空字串表示不指定特定姿勢。此為進階設定。預設：`""`（空字串）。 | COMBO | 是 | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `種子` | 種子控制節點是否應重新執行；無論種子為何，結果皆不具確定性。預設：42。 | INT | 是 | 0 至 2147483647 |

### meshy-t3-preview 輸入

當 `model` 設為 `"meshy-t3-preview"` 時可用。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `topology` | 生成網格的拓撲。四邊形會保留在 FBX 輸出中；GLB 則會轉為三角形。使用 `"quad"` 時，`target_polycount` 計算的是四邊形，上限為 100 至 15,000；使用 `"triangle"` 時則計算三角形，上限為 30,000。預設：`"quad"`。 | COMBO | 是 | `"quad"`<br>`"triangle"` |

**注意：** `enable_pbr`、`texture_prompt`、`texture_image` 與 `texture_resolution` 輸入僅在 `should_texture` 設為 `"true"` 時可用。

**限制條件：**

* `target_polycount` 設定的是網格建立時的面數，而非生成後才套用的上限。在 `"meshy-t3-preview"` 的四邊形模式下，它計算的是四邊形（100 至 15,000），且結果會以四邊形為主。
* 當 `should_texture` 設為 `"true"` 時，`texture_prompt` 與 `texture_image` 不可同時使用。若兩者皆提供，節點會引發錯誤。
* `texture_prompt` 的長度上限為 800 個字元。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `Meshy 工作 ID` | Meshy API 任務的唯一識別碼。 | MESHY_TASK_ID, STRING |
| `GLB` | 以 GLB 格式生成的 3D 模型。 | FILE3DGLB |
| `FBX` | 以 FBX 格式生成的 3D 模型。 | FILE3DFBX |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
