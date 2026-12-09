# Redimensionar imagen/máscara

El nodo Resize Image/Mask proporciona múltiples métodos para cambiar las dimensiones de una imagen o máscara de entrada. Puede escalar mediante un multiplicador, establecer dimensiones específicas, coincidir con el tamaño de otra entrada o ajustar según el recuento de píxeles, utilizando varios métodos de interpolación para la calidad.

## Entradas

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
| --- | --- | --- | --- | --- |
| `entrada` | La imagen o máscara que se va a redimensionar. | IMAGE o MASK | Sí | N/A |
| `tipo_de_redimensionado` | El método utilizado para determinar el nuevo tamaño. Los parámetros requeridos cambian según el tipo seleccionado. | COMBO | Sí | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | El factor de escala. Obligatorio cuando `resize_type` es `SCALE_BY` (predeterminado: 1.00). | FLOAT | No | 0.01 a 8.0 |
| `width` | El ancho objetivo en píxeles. Obligatorio cuando `resize_type` es `SCALE_DIMENSIONS` o `SCALE_WIDTH` (predeterminado: 512). | INT | No | 0 a 8192 |
| `height` | La altura objetivo en píxeles. Obligatorio cuando `resize_type` es `SCALE_DIMENSIONS` o `SCALE_HEIGHT` (predeterminado: 512). | INT | No | 0 a 8192 |
| `crop` | El método de recorte que se aplica cuando las dimensiones no coinciden con la relación de aspecto. Solo disponible cuando `resize_type` es `SCALE_DIMENSIONS` o `MATCH_SIZE` (predeterminado: "center"). | COMBO | No | `"disabled"`<br>`"center"` |
| `longer_size` | El tamaño objetivo para el lado más largo de la imagen. Obligatorio cuando `resize_type` es `SCALE_LONGER_DIMENSION` (predeterminado: 512). | INT | No | 0 a 8192 |
| `shorter_size` | El tamaño objetivo para el lado más corto de la imagen. Obligatorio cuando `resize_type` es `SCALE_SHORTER_DIMENSION` (predeterminado: 512). | INT | No | 0 a 8192 |
| `megapixels` | El número total objetivo de megapíxeles. Obligatorio cuando `resize_type` es `SCALE_TOTAL_PIXELS` (predeterminado: 1.0). | FLOAT | No | 0.01 a 16.0 |
| `match` | Una imagen o máscara cuyas dimensiones se usarán para redimensionar la entrada de modo que coincida. Obligatorio cuando `resize_type` es `MATCH_SIZE`. | IMAGE o MASK | No | N/A |
| `multiple` | El número por el que se hacen divisibles el ancho y la altura; útil para la alineación de latentes (p. ej., 8 o 64). Obligatorio cuando `resize_type` es `SCALE_TO_MULTIPLE` o `STRETCH_TO_MULTIPLE` (predeterminado: 8). `SCALE_TO_MULTIPLE` escala hacia arriba para cubrir el tamaño objetivo y recorta desde el centro de vuelta a dicho tamaño, manteniendo la relación de aspecto; `STRETCH_TO_MULTIPLE` redimensiona al múltiplo menor más cercano sin recortar. | INT | No | 1 a 8192 |
| `método_de_escala` | El algoritmo de interpolación utilizado para el escalado (predeterminado: "area"). | COMBO | Sí | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**Nota:** El parámetro `crop` solo está disponible y es relevante cuando `resize_type` está establecido en `SCALE_DIMENSIONS` o `MATCH_SIZE`. Al usar `SCALE_WIDTH` o `SCALE_HEIGHT`, la otra dimensión se escala automáticamente para mantener la relación de aspecto original.

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
| --- | --- | --- |
| `resized` | La imagen o máscara redimensionada, coincidiendo con el tipo de datos de la entrada. | IMAGE o MASK |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/es.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
