# Meshy: Text to Model (Smart Topology)

This node generates a game-ready mesh from a text prompt at a target face count: triangles with Meshy T2.5, and quads or triangles with Meshy T3 Preview. The topology is built at the requested polycount instead of being decimated afterwards, so the result is ready for a game engine without a separate retopology pass. Quads are kept in the FBX output; the GLB is triangulated.

## Inputs

| Parameter | Description | Data Type | Required | Range |
|-----------|-------------|-----------|----------|-------|
| `model` | Model selector. `"meshy-t2.5"` builds a triangle mesh; `"meshy-t3-preview"` builds quads or triangles. Selecting a model reveals its inputs below. | DYNAMIC_COMBO | Yes | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `prompt` | The text description of the 3D model to generate. | STRING | Yes | 1 to 800 characters |
| `target_polycount` | Approximate number of faces in the generated mesh. Default: 15000. | INT | Yes | 100 to 30000 |
| `pose_mode` | The pose of the generated character. An empty string requests no specific pose. This is an advanced setting. Default: `""` (empty string). | COMBO | Yes | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `seed` | Seed controls whether the node should re-run; results are non-deterministic regardless of seed. Default: 42. | INT | Yes | 0 to 2147483647 |

### meshy-t3-preview Inputs

Available when `model` is set to `"meshy-t3-preview"`.

| Parameter | Description | Data Type | Required | Range |
|-----------|-------------|-----------|----------|-------|
| `topology` | Topology of the generated mesh. Quads are kept in the FBX output; the GLB is triangulated. With `"quad"`, `target_polycount` is limited to 100 to 15,000. Default: `"quad"`. | COMBO | Yes | `"quad"`<br>`"triangle"` |

**Constraints:**

* The prompt must contain between 1 and 800 characters.
* `target_polycount` is the number of faces the mesh is built from, not a limit applied after generation.

## Outputs

| Output Name | Description | Data Type |
|-------------|-------------|-----------|
| `meshy_task_id` | The unique identifier of the Meshy API task. | MESHY_TASK_ID, STRING |
| `GLB` | The generated 3D model in GLB format. | FILE3DGLB |
| `FBX` | The generated 3D model in FBX format. | FILE3DFBX |

> This documentation was AI-generated. If you find any errors or have suggestions for improvement, please feel free to contribute! [Edit on GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/en.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
