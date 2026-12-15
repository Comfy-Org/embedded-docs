# Etapa de aumento de resolución de Trellis2

Este nodo escala un latente de forma a coordenadas dispersas de alta resolución y prepara la segunda pasada de muestreo de la etapa de forma en la resolución objetivo. Adjunta metadatos por etapa al condicionamiento para que el modelo pueda consumirlos durante la generación.

## Entradas

| Parámetro | Descripción | Tipo de datos | Requerido | Rango |
|-----------|-------------|-----------|----------|-------|
| `positivo` | El condicionamiento positivo al que se adjuntan los metadatos de forma de la etapa de escalado. | CONDITIONING | Sí | |
| `negativo` | El condicionamiento negativo al que se adjuntan los metadatos de forma de la etapa de escalado. | CONDITIONING | Sí | |
| `latent de forma` | El latente de forma generado por el primer KSampler de la etapa de forma. | LATENT | Sí | |
| `vae` | El VAE de Trellis2 utilizado para decodificar el latente de forma en coordenadas dispersas de alta resolución. | VAE | Sí | |
| `resolución objetivo` | Resolución de vóxel de la forma escalada. Mayor = más detalle, más VRAM. Predeterminado: 1024. | INT | Sí | 1024 - 2048 (paso 128) |

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|-------------|-------------|-----------|
| `positivo` | Condicionamiento positivo con los metadatos de forma de la etapa de escalado adjuntos. | CONDITIONING |
| `negativo` | Condicionamiento negativo con los metadatos de forma de la etapa de escalado adjuntos. | CONDITIONING |
| `latent` | Latente rellenado con ceros, preparado para la segunda pasada de muestreo de la etapa de forma en la resolución objetivo, que transporta las coordenadas escaladas, los recuentos de coordenadas por muestra y los metadatos de resolución de coordenadas. | LATENT |

## Uso de un latente de forma de resolución 64

El decodificador de estructura proporciona una rejilla de vóxeles de resolución 32 o 64. `Trellis2ShapeStage` usa esa rejilla para preparar la primera pasada de muestreo de forma. `Trellis2UpsampleStage` aplica cuatro bloques de escalado al latente de forma generado por el primer muestreador, dando una rejilla de 512 a partir de una resolución de 32 o una de 1024 a partir de una resolución de 64. El nodo usa una escala de coordenadas fija de 512; con una rejilla de 1024, esto puede cuantizar mal las coordenadas y dañar la malla. 512 y 1024 son los tamaños de la rejilla intermedia de coordenadas dispersas, no de la rejilla del latente devuelto. En ComfyUI v0.43.1, el latente devuelto registra una resolución nominal de la rejilla de coordenadas de `target_resolution // 16` (por ejemplo, 1024 → 64).

En un flujo de resolución 64, omita `Trellis2UpsampleStage` y la segunda pasada de muestreo de forma. Conecte la salida LATENT del primer muestreador de la etapa de forma a `VaeDecodeShapeTrellis.samples` y el VAE de TRELLIS.2 adecuado a `VaeDecodeShapeTrellis.vae`. Omitir el escalado puede cambiar el resultado. La decodificación directa aún puede producir una malla muy densa; decímela si es necesario antes de operaciones que consuman mucha memoria. Las pruebas limitadas a la geometría no demuestran que funcionen la generación de texturas, el procesamiento UV o el horneado en 4K. No se ha demostrado que la discrepancia de coordenadas sea la única causa del error de falta de memoria (OOM) comunicado.

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/es.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
