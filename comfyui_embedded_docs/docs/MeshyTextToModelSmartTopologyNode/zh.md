# Meshy：文本转模型（智能拓扑）

此节点根据文本提示词，按目标面数生成可用于游戏的网格：使用 Meshy T2.5 生成三角面，使用 Meshy T3 Preview 生成四边形面或三角面。拓扑结构直接按所需面数构建，而不是在生成后再做减面处理，因此结果可直接用于游戏引擎，无需额外的重拓扑步骤。FBX 输出中会保留四边形面；GLB 输出会被三角化。

## 输入

| 参数 | 描述 | 数据类型 | 是否必填 | 取值范围 |
|------|------|----------|----------|----------|
| `模型` | 模型选择器。`"meshy-t2.5"` 构建三角面网格；`"meshy-t3-preview"` 构建四边形面或三角面网格。选择模型后，下方会显示其对应的输入项。 | DYNAMIC_COMBO | 是 | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `提示词` | 要生成的 3D 模型的文本描述。 | STRING | 是 | 1 到 800 个字符 |
| `目标面数` | 生成网格中面的大致数量。默认：15000。 | INT | 是 | 100 到 30000 |
| `pose_mode` | 生成角色的姿势。空字符串表示不指定特定姿势。这是高级设置。默认：`""`（空字符串）。 | COMBO | 是 | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `seed` | 种子控制节点是否重新运行；无论种子为何，结果都是非确定性的。默认：42。 | INT | 是 | 0 到 2147483647 |

### meshy-t3-preview 输入

当 `model` 设为 `"meshy-t3-preview"` 时可用。

| 参数 | 描述 | 数据类型 | 是否必填 | 取值范围 |
|------|------|----------|----------|----------|
| `topology` | 生成网格的拓扑类型。FBX 输出中会保留四边形面；GLB 输出会被三角化。当设为 `"quad"` 时，`target_polycount` 限制为 100 到 15,000。默认：`"quad"`。 | COMBO | 是 | `"quad"`<br>`"triangle"` |

**约束：**

* 提示词长度必须在 1 到 800 个字符之间。
* `target_polycount` 是构建网格时使用的面数，而不是在生成后施加的限制。

## 输出

| 输出名称 | 描述 | 数据类型 |
|----------|------|----------|
| `meshy_task_id` | Meshy API 任务的唯一标识符。 | MESHY_TASK_ID, STRING |
| `GLB` | 以 GLB 格式生成的 3D 模型。 | FILE3DGLB |
| `FBX` | 以 FBX 格式生成的 3D 模型。 | FILE3DFBX |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/zh.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
