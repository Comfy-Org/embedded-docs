# Trellis2 Upsample Stage

This node prepares a second round of shape sampling at the target resolution. It upsamples the sparse coordinates from the first pass and adds the stage metadata to the conditioning.

## Inputs

| Parameter | Description | Data Type | Required | Range |
|-----------|-------------|-----------|----------|-------|
| `positive` | The positive conditioning to which the upsampling-stage shape metadata is attached. | CONDITIONING | Yes | |
| `negative` | The negative conditioning to which the upsampling-stage shape metadata is attached. | CONDITIONING | Yes | |
| `shape_latent` | The LATENT output of the first `KSampler` in the shape stage. | LATENT | Yes | |
| `vae` | The TRELLIS.2 shape VAE that decodes the shape latent into sparse coordinates. | VAE | Yes | |
| `target_resolution` | The voxel resolution of the upsampled shape. Higher values can add detail and require more VRAM. The default is 1024. | INT | Yes | 1024 - 2048 (step 128) |

## Outputs

| Output Name | Description | Data Type |
|-------------|-------------|-----------|
| `positive` | Positive conditioning with the upsampling-stage shape metadata attached. | CONDITIONING |
| `negative` | Negative conditioning with the upsampling-stage shape metadata attached. | CONDITIONING |
| `latent` | A zero-filled latent for the second shape sampling pass. It carries the quantized coordinates, the coordinate count for each sample and the nominal grid resolution. | LATENT |

## Workaround for a structure resolution of 64

`VaeDecodeStructureTrellis2` produces a voxel grid at resolution 32 or 64. `Trellis2ShapeStage` uses that grid to prepare the first shape sampling pass. `Trellis2UpsampleStage` applies four upsampling blocks to the resulting shape latent. Each block doubles the resolution, so the intermediate grid of sparse coordinates grows from 32 to 512 or from 64 to 1024.

In ComfyUI v0.43.1, the node quantizes coordinates using a fixed input scale of 512. On the 1024 grid, this can put coordinates outside the intended range and corrupt the mesh. The returned latent records `target_resolution // 16` as its nominal grid resolution (64 for a target of 1024).

1. Bypass `Trellis2UpsampleStage` and the second shape sampling pass.
2. Connect the LATENT output of the first shape-stage `KSampler` directly to `VaeDecodeShapeTrellis.samples`.
3. Connect the same TRELLIS.2 shape VAE to both `VaeDecodeStructureTrellis2.vae` and `VaeDecodeShapeTrellis.vae`.

Skipping the upsampling pass can change the result. Direct decoding can still produce a very dense mesh. If needed, decimate the mesh before memory-intensive operations.

The geometry-only test did not cover texture generation, UV processing or 4K baking. These steps can still run out of memory. The coordinate mismatch has not been shown to be the sole cause of the reported out-of-memory error (OOM).

> This documentation was AI-generated. If you find any errors or have suggestions for improvement, please feel free to contribute! [Edit on GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/en.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
