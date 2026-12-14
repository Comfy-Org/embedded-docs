# Kling 4.5 Draft to Final

Renderiza un borrador de Kling 4.5 de 480p como el mismo video a 1080p, con las mismas tomas, movimiento y audio. Proporciona la salida `draft_id` de una ejecución de Kling 4.5 Text to Video o Image to Video a 480p, o un ID de borrador pegado. Cada ejecución se factura nuevamente a la tarifa de 1080p por la duración del borrador.

## Entradas

### Entradas comunes

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|---------------|-------------|-------|
| `model` | Selector de modelo. `"kling-4.5-preview"` finaliza borradores a 1080p. Al seleccionar un modelo, se muestran sus entradas a continuación. | DYNAMIC_COMBO | Sí | `"kling-4.5-preview"` |

### Entradas de kling-4.5-preview

Estas entradas aparecen cuando `model` se establece en `"kling-4.5-preview"`.

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|---------------|-------------|-------|
| `draft_id` | La salida `draft_id` de una ejecución de Kling 4.5 Text to Video o Image to Video a 480p, o un ID de borrador pegado. Establece el control de semilla de ese nodo en fijo; de lo contrario, la siguiente ejecución genera un nuevo borrador en lugar de reutilizar el que revisaste. Un borrador se puede finalizar durante 14 días. Predeterminado: cadena vacía. | STRING | Sí | - |
| `resolution` | Resolución del video final renderizado. Kling 4.5 Draft to Final solo renderiza en 1080p. | COMBO | Sí | `"1080p"` |

**Restricciones y comportamiento:**

* El `draft_id` debe ser una cadena no vacía.
* Un borrador se puede finalizar durante 14 días después de crearse.

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|------------------|-------------|---------------|
| `video` | El video generado, descargado del proveedor una vez finalizada la tarea. | VIDEO |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/es.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
