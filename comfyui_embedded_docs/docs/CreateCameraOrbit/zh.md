# 创建相机环绕

围绕第一个相机的目标构建一组相机装置：默认是转台，设置 `pitch` 时为倾斜扫描，还可选正向下和向上的视图。连接网格而不是相机时，会环绕一个为其取景的前置相机。Render Mesh 为每个相机渲染一张图像，Bake Texture From Views 将这些图像投影回网格。

## 输入

| 参数 | 描述 | 数据类型 | 必需 | 范围 |
| --- | --- | --- | --- | --- |
| `camera_info` | 轨道的第一个相机。相机列表会环绕其中的每个相机。网格则从为其取景的前置相机开始。 | LOAD3D_CAMERA / MESH | 是 | - |
| `数量` | 沿扫描均匀间隔的相机。默认：4。 | INT | 是 | 1 到 64 |
| `偏航` | 围绕目标的总旋转角度，方向遵循 Create Camera Info 的 yaw 方向。整圈旋转会停在第一个相机前一步；其他扫描结束于最后一个相机。默认：360.0。 | FLOAT | 是 | -720.0 到 720.0（步长：1.0） |
| `俯仰` | 越过目标的总倾斜角度，正值上升，方向同 Create Camera Info 的 pitch；超过 90 度时相机会越过顶部。整圈旋转像 `yaw` 一样循环。默认：0.0。 | FLOAT | 是 | -720.0 到 720.0（步长：1.0） |
| `极点` | 在轨道之后添加的正对目标向下和/或向上的视图。它们的图像顶部背向输入相机。默认：`"none"`。 | DYNAMIC_COMBO | 是 | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | 从输入相机到轨道第一个相机的旋转，方向遵循 Create Camera Info 的 yaw 方向。默认：0.0。 | FLOAT | 否 | -360.0 到 360.0（步长：1.0） |
| `start_pitch` | 从输入相机到轨道第一个相机的倾斜，正值上升，方向同 Create Camera Info 的 pitch。默认：0.0。 | FLOAT | 否 | -360.0 到 360.0（步长：1.0） |

### tilted top and bottom 输入

当 `poles` 设置为 `"tilted top and bottom"` 时可用。

| 参数 | 描述 | 数据类型 | 必需 | 范围 |
| --- | --- | --- | --- | --- |
| `tilt` | 这对视图从正下和正上方向倾斜的角度：顶部视图朝向输入相机，底部视图背离输入相机。默认：45.0。 | FLOAT | 是 | -90.0 到 90.0（步长：1.0） |

## 输出

| 输出名称 | 描述 | 数据类型 |
| --- | --- | --- |
| `camera_info` | 该装置的相机列表，按轨道顺序排列，随后是极点视图。 | LOAD3D_CAMERA |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/zh.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
