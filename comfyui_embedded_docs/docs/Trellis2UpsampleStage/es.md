# Etapa de aumento de resolución de Trellis2

Este nodo prepara la segunda pasada de muestreo de la forma a la resolución objetivo. A partir del latente de forma de la primera pasada, aumenta la resolución de las coordenadas dispersas y añade los metadatos de la etapa al condicionamiento.

## Entradas

| Parámetro | Descripción | Tipo de datos | Requerido | Rango |
|-----------|-------------|-----------|----------|-------|
| `positivo` | El condicionamiento positivo (`positive`) al que se adjuntan los metadatos de forma de la etapa de escalado. | CONDITIONING | Sí | |
| `negativo` | El condicionamiento negativo (`negative`) al que se adjuntan los metadatos de forma de la etapa de escalado. | CONDITIONING | Sí | |
| `latent de forma` | El latente de forma (`shape_latent`) que entrega la salida LATENT del primer `KSampler` de la etapa de forma. | LATENT | Sí | |
| `vae` | El VAE de forma de TRELLIS.2 que decodifica el latente de forma en coordenadas dispersas. | VAE | Sí | |
| `resolución objetivo` | Resolución de vóxel de la forma escalada (`target_resolution`). Los valores más altos pueden mejorar el detalle y requieren más VRAM. El valor predeterminado es 1024. | INT | Sí | 1024 - 2048 (paso 128) |

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|-------------|-------------|-----------|
| `positivo` | Condicionamiento positivo (`positive`) con los metadatos de forma de la etapa de escalado adjuntos. | CONDITIONING |
| `negativo` | Condicionamiento negativo (`negative`) con los metadatos de forma de la etapa de escalado adjuntos. | CONDITIONING |
| `latent` | Latente relleno de ceros para la segunda pasada de muestreo de la forma. Incluye las coordenadas cuantizadas, su número por muestra y la resolución nominal de la rejilla. | LATENT |

## Solución alternativa para una resolución de estructura de 64

`VaeDecodeStructureTrellis2` genera una rejilla de vóxeles de resolución 32 o 64. `Trellis2ShapeStage` usa esa rejilla para preparar la primera pasada de muestreo de la forma. `Trellis2UpsampleStage` aplica cuatro bloques de aumento de resolución al latente de forma resultante. Cada bloque duplica la resolución, de modo que la rejilla intermedia de coordenadas dispersas pasa de 32 a 512 o de 64 a 1024.

En ComfyUI v0.43.1, el nodo cuantiza las coordenadas con una escala de entrada fija de 512. En la rejilla de 1024, algunas coordenadas pueden quedar fuera del intervalo previsto y dañar la malla. El latente devuelto registra `target_resolution // 16` como resolución nominal de la rejilla (64 para una resolución objetivo de 1024).

1. Omita `Trellis2UpsampleStage` y la segunda pasada de muestreo de la forma.
2. Conecte la salida LATENT del primer `KSampler` de la etapa de forma directamente a `VaeDecodeShapeTrellis.samples`.
3. Conecte el mismo VAE de forma de TRELLIS.2 a `VaeDecodeStructureTrellis2.vae` y a `VaeDecodeShapeTrellis.vae`.

Omitir el aumento de resolución puede cambiar el resultado. La decodificación directa aún puede generar una malla muy densa. Si es necesario, reduzca el número de polígonos de la malla antes de realizar operaciones que consuman mucha memoria.

La prueba solo abarcó la geometría. No se probaron la generación de texturas, el procesamiento de coordenadas UV ni el horneado en 4K. Estas operaciones aún pueden agotar la memoria. No se ha demostrado que la discrepancia de escala sea la única causa del error de falta de memoria (OOM) comunicado.

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/es.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
