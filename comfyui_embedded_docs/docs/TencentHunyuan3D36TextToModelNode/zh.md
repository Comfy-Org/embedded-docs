# Hy3D 3.6: Text to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）根据文本提示词生成带贴图的 3D 模型。可选择风格与面数预算，也可选择仅返回无贴图的纯几何网格。

## 输入

### 通用输入

| 参数 | 描述 | 数据类型 | 必填 | 取值范围 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 待生成模型的文本描述。最多 1024 个字符。 | STRING | 是 | 1 到 1024 个字符 |
| `style` | 生成模型的风格。`qinghuaci` 为青花瓷。（默认：`"none"`） | COMBO | 是 | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | 近似目标面数；实际结果可能不同。（默认：500000） | INT | 是 | 1000 到 2000000 |
| `generate_type` | 节点生成的内容。`"Geometry"` 仅返回无贴图的 GLB 网格。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | 种子用于控制节点是否重新运行；无论种子为何，结果都是非确定性的。（默认：42） | INT | 是 | 0 到 2147483647 |

### "Normal" 输入

当 `generate_type` 设为 `"Normal"` 时，这些输入项才会显示。

| 参数 | 描述 | 数据类型 | 必填 | 取值范围 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 生成贴图的分辨率。（默认：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基于物理的渲染（PBR）材质贴图。（默认：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 将光照和阴影烘焙到贴图中。关闭后保留平坦的基础颜色，可在 3D 应用中正确重新受光。（默认：False） | BOOLEAN | 是 | True<br>False |

**约束条件：**

* 提示词必须至少包含 1 个字符，最多 1024 个字符。
* `face_count` 仅为近似目标值；服务返回的网格面数可能不同。
* 当 `generate_type` 设为 `"Geometry"` 时，仅 GLB 输出有内容；OBJ 和贴图输出保持为空。

## 输出

| 输出名称 | 描述 | 数据类型 |
|-------------|-------------|-----------|
| `GLB` | 生成的 GLB 格式模型。 | FILE3DGLB |
| `OBJ` | 生成的 OBJ 格式模型及其贴图。仅几何体模式下为空。 | FILE3DOBJ |
| `texture_image` | 基础颜色贴图。 | IMAGE |
| `metallic` | 金属度贴图。 | IMAGE |
| `normal` | 法线贴图。 | IMAGE |
| `roughness` | 粗糙度贴图。 | IMAGE |

> 本文档由 AI 生成。如果您发现任何错误或有改进建议，欢迎贡献！ [在 GitHub 上编辑](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/zh.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
