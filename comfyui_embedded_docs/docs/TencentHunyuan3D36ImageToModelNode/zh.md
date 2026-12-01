# Hy3D 3.6: Image(s) to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）可从一张或多张图像生成带纹理的 3D 模型。必须提供正面视图，最多可再连接三个视图以改善结果。

## 输入

### 通用输入

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `image` | 主体的正面视图。 | IMAGE | 是 | - |
| `image_left` | 主体的左侧视图。可选。 | IMAGE | 否 | - |
| `image_right` | 主体的右侧视图。可选。 | IMAGE | 否 | - |
| `image_back` | 主体的背面视图。可选。 | IMAGE | 否 | - |
| `face_count` | 近似目标面数；实际结果可能有所不同。（默认：500000） | INT | 是 | 1000 到 2000000 |
| `generate_type` | 节点生成的内容。`"Geometry"` 仅返回未带纹理的网格，格式为 GLB。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | 种子控制节点是否应重新运行；无论种子如何，结果都是不确定的。（默认：42） | INT | 是 | 0 到 2147483647 |

### "Normal" 输入

当 `generate_type` 设置为 `"Normal"` 时，会显示这些输入。

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 所生成纹理的分辨率。（默认：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基于物理的渲染材质贴图。（默认：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 将光照和阴影烘焙到纹理中。关闭时会保留平坦的底色，使其在 3D 应用中能正确地重新受光。（默认：False） | BOOLEAN | 是 | True<br>False |

**约束：**

* 每张连接的图像每边至少为 128 像素。
* 上传前，图像长边最多会缩小到 4900 像素。
* 连接 `image_left`、`image_right` 或 `image_back` 中任意一个，都会将请求切换为多视图模式。
* `face_count` 仅为近似目标值；服务可能返回面数不同的网格。
* 当 `generate_type` 设置为 `"Geometry"` 时，只会填充 GLB 输出；OBJ 和纹理输出保持为空。

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `GLB` | 生成的模型，格式为 GLB。 | FILE3DGLB |
| `OBJ` | 生成的模型，格式为 OBJ，并包含其纹理。仅几何模式下为空。 | FILE3DOBJ |
| `texture_image` | 基础颜色纹理。 | IMAGE |
| `metallic` | 金属度贴图。 | IMAGE |
| `normal` | 法线贴图。 | IMAGE |
| `roughness` | 粗糙度贴图。 | IMAGE |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/zh.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
