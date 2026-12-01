# Hy3D 3.6: Text to Model

使用 Hunyuan3D 3.6 (Hy3D 3.6) 根据文本提示词生成带纹理的 3D 模型。可选择风格与面数预算，并可选择返回不带纹理的纯几何网格。

## 输入

### 通用输入

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 要生成的模型的文本描述。最多 1024 个字符。 | STRING | 是 | 1 到 1024 个字符 |
| `style` | 生成模型的风格。`qinghuaci` 为青花瓷。（默认：`"none"`） | COMBO | 是 | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | 近似的目标面数；实际结果可能不同。（默认：500000） | INT | 是 | 1000 到 2000000 |
| `generate_type` | 节点生成的内容。`"Geometry"` 仅返回未贴图的网格，格式为 GLB。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | 种子控制节点是否应重新运行；无论种子如何，结果都是非确定性的。（默认：42） | INT | 是 | 0 到 2147483647 |

### "Normal" 输入

当 `generate_type` 设为 `"Normal"` 时，将显示这些输入。

| 参数 | 描述 | 数据类型 | 必填 | 范围 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 生成纹理的分辨率。（默认：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基于物理的渲染材质贴图。（默认：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 将光照与阴影烘焙到纹理中。关闭时保留平坦的基础色，可在 3D 应用中正确重新打光。（默认：False） | BOOLEAN | 是 | True<br>False |

**约束条件：**

* 提示词必须包含至少 1 个字符，最多 1024 个字符。
* `face_count` 仅为近似目标；返回的网格面数可能不同。
* 当 `generate_type` 设为 `"Geometry"` 时，仅填充 GLB 输出；OBJ 与纹理输出保持为空。

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `GLB` | 以 GLB 格式生成的模型。 | FILE3DGLB |
| `OBJ` | 以 OBJ 格式生成的模型。纹理通过单独的纹理输出提供；仅生成几何体时该输出为空。 | FILE3DOBJ |
| `texture_image` | 基础颜色纹理。 | IMAGE |
| `metallic` | 金属度贴图。若结果中没有该贴图，则为 1x1 的黑色图像。 | IMAGE |
| `normal` | 法线贴图。若结果中没有该贴图，则为 1x1 的黑色图像。 | IMAGE |
| `roughness` | 粗糙度贴图。若结果中没有该贴图，则为 1x1 的黑色图像。 | IMAGE |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/zh.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
