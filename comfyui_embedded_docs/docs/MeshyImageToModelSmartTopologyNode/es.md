# Meshy: Imagen a modelo (topología inteligente)

Este nodo genera una malla lista para juegos a partir de una imagen de referencia con un número objetivo de caras: triángulos con Meshy T2.5, y quads o triángulos con Meshy T3 Preview. La topología se construye con el polycount solicitado en lugar de decimarse después, por lo que el resultado está listo para un motor de juego sin una pasada de retopología separada. Los quads se mantienen en la salida FBX; el GLB se triangula.

## Entradas

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `modelo` | Selector de modelo. `"meshy-t2.5"` construye una malla de triángulos; `"meshy-t3-preview"` construye quads o triángulos. Seleccionar un modelo revela sus entradas a continuación. | DYNAMIC_COMBO | Sí | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `imagen` | La imagen de referencia a partir de la cual se genera el modelo. | IMAGE | Sí | - |
| `recuento_de_polígonos_objetivo` | Número aproximado de caras en la malla generada. Predeterminado: 15000. | INT | Sí | 100 a 30000 |
| `debe_texturizar` | Determina si se generan texturas. `"false"` omite la fase de texturizado y devuelve una malla sin texturar. | DYNAMIC_COMBO | Sí | `"true"`<br>`"false"` |
| `enable_pbr` | Genera mapas PBR (metálico, rugosidad, normal) además del color base. Esta entrada solo está disponible cuando `should_texture` está establecido en `"true"`. Predeterminado: `False`. | BOOLEAN | No | - |
| `texture_prompt` | Prompt de texto para guiar el proceso de texturizado. Máximo 800 caracteres. No se puede usar al mismo tiempo que `texture_image`. Esta entrada solo está disponible cuando `should_texture` está establecido en `"true"`. Predeterminado: `""` (cadena vacía). | STRING | No | 1 a 800 caracteres |
| `texture_image` | Imagen de referencia para el proceso de texturizado. Solo se puede usar uno de `texture_image` o `texture_prompt` al mismo tiempo. Esta entrada solo está disponible cuando `should_texture` está establecido en `"true"`. | IMAGE | No | - |
| `texture_resolution` | Resolución de textura. Resoluciones más altas capturan más detalle de superficie. Esta entrada solo está disponible cuando `should_texture` está establecido en `"true"`. | COMBO | No | `"2k"`<br>`"4k"`<br>`"8k"` |
| `modo_de_pose` | La pose del personaje generado. Una cadena vacía indica que no se solicita ninguna pose específica. Esta es una configuración avanzada. Predeterminado: `""` (cadena vacía). | COMBO | Sí | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `semilla` | La semilla controla si el nodo debe volver a ejecutarse; los resultados no son deterministas independientemente de la semilla. Predeterminado: 42. | INT | Sí | 0 a 2147483647 |

### Entradas de meshy-t3-preview

Disponible cuando `model` está establecido en `"meshy-t3-preview"`.

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `topology` | Topología de la malla generada. Los quads se mantienen en la salida FBX; el GLB se triangula. Con `"quad"`, `target_polycount` está limitado de 100 a 15,000. Predeterminado: `"quad"`. | COMBO | Sí | `"quad"`<br>`"triangle"` |

**Nota:** Las entradas `enable_pbr`, `texture_prompt`, `texture_image` y `texture_resolution` solo están disponibles cuando `should_texture` está establecido en `"true"`.

**Restricciones:**

* `target_polycount` es el número de caras a partir del cual se construye la malla, no un límite aplicado después de la generación.
* Cuando `should_texture` está establecido en `"true"`, `texture_prompt` y `texture_image` no se pueden usar al mismo tiempo. Si se proporcionan ambos, el nodo genera un error.
* `texture_prompt` tiene una longitud máxima de 800 caracteres.

## Salidas

| Nombre de salida | Descripción | Tipo de dato |
|------------------|-------------|--------------|
| `id_de_tarea_meshy` | El identificador único de la tarea de la API de Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | El modelo 3D generado en formato GLB. | FILE3DGLB |
| `FBX` | El modelo 3D generado en formato FBX. | FILE3DFBX |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/es.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
