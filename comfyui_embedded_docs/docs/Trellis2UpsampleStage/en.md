# Trellis2 Upsample Stage

This node upscales a shape latent into high-resolution sparse coordinates and prepares the second shape-stage sampling pass at the target resolution. It attaches per-stage metadata to the conditioning so the model can consume it during generation.

## Inputs

| Parameter | Description | Data Type | Required | Range |
|-----------|-------------|-----------|----------|-------|
| `positive` | The positive conditioning to which the upsampling-stage shape metadata is attached. | CONDITIONING | Yes | |
| `negative` | The negative conditioning to which the upsampling-stage shape metadata is attached. | CONDITIONING | Yes | |
| `shape_latent` | The shape LATENT output from the first shape-stage KSampler. | LATENT | Yes | |
| `vae` | The Trellis2 VAE used to decode the shape latent into high-resolution sparse coordinates. | VAE | Yes | |
| `target_resolution` | Voxel resolution of the upsampled shape. Higher = more detail, more VRAM. Default: 1024. | INT | Yes | 1024 - 2048 (step 128) |

## Outputs

| Output Name | Description | Data Type |
|-------------|-------------|-----------|
| `positive` | Positive conditioning with the upsampling-stage shape metadata attached. | CONDITIONING |
| `negative` | Negative conditioning with the upsampling-stage shape metadata attached. | CONDITIONING |
| `latent` | Zero-filled latent prepared for the second shape-stage sampling pass at the target resolution, carrying the upsampled coordinates, per-sample coordinate counts, and coordinate resolution metadata. | LATENT |

## Using a 64-resolution shape latent

The structure decoder supplies a voxel grid at resolution 32 or 64. `Trellis2ShapeStage` uses that grid to prepare the first shape-sampling pass. `Trellis2UpsampleStage` applies four upsampling blocks to the shape latent produced by that first sampler, yielding a 512-grid from resolution 32 or a 1024-grid from resolution 64. The node uses a fixed coordinate scale of 512; on the 1024-grid, this can quantize coordinates incorrectly and corrupt the mesh. The intermediate sparse coordinate grid sizes are 512 and 1024; they are not the returned latent grid sizes. In ComfyUI v0.43.1, the returned latent instead records a nominal coordinate-grid resolution of `target_resolution // 16` (for example, 1024 → 64).

For a 64-resolution workflow, bypass `Trellis2UpsampleStage` and the second shape-sampling pass. Connect the first shape-stage sampler's LATENT output to `VaeDecodeShapeTrellis.samples` and the appropriate TRELLIS.2 VAE to `VaeDecodeShapeTrellis.vae`. Skipping upsampling can change the output. Direct decoding can still produce an extremely dense mesh; decimate it if necessary before memory-intensive operations. Geometry-only testing does not establish successful texture generation, UV processing, or 4K baking. The coordinate mismatch has not been established as the sole cause of the reported out-of-memory error (OOM).

> This documentation was AI-generated. If you find any errors or have suggestions for improvement, please feel free to contribute! [Edit on GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/en.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
