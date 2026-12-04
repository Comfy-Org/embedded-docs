# LTX Video Compositing

LTX Video Compositing is an API node that blends an element pasted over footage into the shot. You connect the rough composite, where the element already sits over the plate, and LTX matches the element's light and color to the shot, softens the edges and adds contact shadows and reflections. The output keeps the size, frame rate, frame count and audio of the input video.

## Inputs

| Parameter | Description | Data Type | Required | Range |
|-----------|-------------|-----------|----------|-------|
| `video` | The rough composite: the element already placed over the footage. Must run at 20 to 60 frames per second, last at most 20 seconds, and be at least 448x256 and at most 3840x2176 in either orientation. | VIDEO | Yes | — |
| `prompt` | Describe the finished shot: the pasted element and where it sits, where the light comes from, and the shadows or reflections you want. Naming another object or position makes LTX add one. Leave empty to let LTX keep the composite close to the input. (default: empty) | STRING | Yes | Up to 5000 characters |
| `seed` | Seed determines whether the node should re-run; results are non-deterministic regardless of seed. (default: 42) | INT | Yes | 0 to 4294967295 |

**Note:** The frame count limit depends on the resolution of the input video: up to 1689 frames at 1280x720 or smaller, 761 frames at 1080p, 417 frames at 1440p, and 185 frames at 4K. Re-time or trim longer clips before connecting them. The `prompt` may be left empty; LTX then relies on the composite alone.

## Outputs

| Output Name | Description | Data Type |
|-------------|-------------|-----------|
| `video` | The composited video returned by the LTX API. It matches the size, frame rate and frame count of the input, and keeps the input audio. | VIDEO |

> This documentation was AI-generated. If you find any errors or have suggestions for improvement, please feel free to contribute! [Edit on GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/en.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
