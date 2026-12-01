# Hy3D 3.6: Image(s) to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）从一张或多张图像生成带纹理的 3D 模型。必须提供前视图，并且最多可连接三个额外视图来改善结果。

## 输入

### 通用输入

| 参数 | 描述 | 数据类型 | 必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `image` | 主体的前视图。 | IMAGE | 是 | - |
| `image_left` | 主体的左视图。可选。 | IMAGE | 否 | - |
| `image_right` | 主体的右视图。可选。 | IMAGE | 否 | - |
| `image_back` | 主体的后视图。可选。 | IMAGE | 否 | - |
| `face_count` | 近似目标面数；结果可能不同。（默认：500000） | INT | 是 | 1000 到 2000000 |
| `generate_type` | 节点生成的内容。`"Geometry"` 仅以 GLB 形式返回未加纹理的网格。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | `seed` 控制节点是否应重新运行；无论 `seed` 为何，结果都是非确定性的。（默认：42） | INT | 是 | 0 到 2147483647 |

### "Normal" 输入

当 `generate_type` 设置为 `"Normal"` 时，这些输入会出现。

| 参数 | 描述 | 数据类型 | 必需 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 生成纹理的分辨率。（默认：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基于物理的渲染材质贴图。（默认：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 将光照和阴影烘焙到纹理中。关闭时保留平坦的基础颜色，在 3D 应用中可正确重新打光。（默认：False） | BOOLEAN | 是 | True<br>False |

**约束：**

* 每张图像在上传前会按长边最大 4900 像素进行缩小，之后每边仍必须至少为 128 像素。
* 连接 `image_left`、`image_right` 或 `image_back` 中的任意一个，会将请求切换为多视图模式。
* `face_count` 仅为近似目标；返回的网格面数可能不同。
* 当 `generate_type` 设置为 `"Geometry"` 时，仅填充 GLB 输出；OBJ 和纹理输出保持为空。

## 输出

| 输出名 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `GLB` | 生成的 GLB 格式模型。 | FILE3DGLB |
| `OBJ` | 生成的 OBJ 格式模型及其纹理。仅生成几何体时为空。 | FILE3DOBJ |
| `texture_image` | 基础颜色纹理。 | IMAGE |
| `metallic` | 金属度贴图。当结果没有该贴图时，为黑色 1x1 图像。 | IMAGE |
| `normal` | 法线贴图。当结果没有该贴图时，为黑色 1x1 图像。 | IMAGE |
| `roughness` | 粗糙度贴图。当结果没有该贴图时，为黑色 1x1 图像。 | IMAGE |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/zh.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
