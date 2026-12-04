# LTX Video Compositing

LTX Video Compositing es un nodo de API que integra un elemento pegado sobre metraje dentro de la toma. Conectas el compuesto preliminar, donde el elemento ya está colocado sobre el plano, y LTX iguala la luz y el color del elemento con la toma, suaviza los bordes y añade sombras de contacto y reflejos. La salida conserva el tamaño, la velocidad de fotogramas, la cantidad de fotogramas y el audio del video de entrada.

## Entradas

| Parámetro | Descripción | Tipo de datos | Requerido | Rango |
|-----------|-------------|---------------|-----------|-------|
| `video` | El compuesto preliminar: el elemento ya colocado sobre el metraje. Debe tener una velocidad de 20 a 60 fotogramas por segundo, durar como máximo 20 segundos y ser de al menos 448x256 y como máximo 3840x2176 en cualquiera de las orientaciones. | VIDEO | Sí | — |
| `prompt` | Describe la toma final: el elemento pegado y dónde está colocado, de dónde viene la luz y las sombras o reflejos que deseas. Si nombras otro objeto o posición, LTX añadirá uno. Déjalo vacío para que LTX mantenga el compuesto cerca de la entrada. (predeterminado: vacío) | STRING | Sí | Hasta 5000 caracteres |
| `seed` | La semilla determina si el nodo debe volver a ejecutarse; los resultados no son deterministas independientemente de la semilla. (predeterminado: 42) | INT | Sí | 0 a 4294967295 |

**Nota:** El límite de cantidad de fotogramas depende de la resolución del video de entrada: hasta 1689 fotogramas a 1280x720 o menos, 761 fotogramas a 1080p, 417 fotogramas a 1440p y 185 fotogramas a 4K. Reajusta la duración o recorta los clips más largos antes de conectarlos. El `prompt` puede dejarse vacío; en ese caso, LTX se basa únicamente en el compuesto.

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|------------------|-------------|---------------|
| `video` | El video compuesto devuelto por la API de LTX. Coincide con el tamaño, la velocidad de fotogramas y la cantidad de fotogramas de la entrada, y conserva el audio de entrada. | VIDEO |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/es.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
