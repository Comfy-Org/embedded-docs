# Ideogram 4.6 Magic Prompt

The Ideogram 4.6 Magic Prompt node expande un prompt corto en la leyenda JSON estructurada que lee Ideogram 4.6, estimulando el LoRA de magic prompt de la forma en que fue entrenado. Conecte imágenes de referencia para escribir una leyenda de instrucción de edición en su lugar; la primera imagen es la que se está editando. La leyenda se devuelve como una cadena JSON de una sola línea para un codificador de texto que se ejecuta sin el LoRA.

## Entradas

| Parámetro | Descripción | Tipo de datos | Requerido | Rango |
|-----------|-------------|---------------|-----------|-------|
| `clip` | Qwen3-VL-8B con el LoRA de magic prompt aplicado. Codifique la leyenda con el codificador de texto sin el LoRA. | CLIP | Sí | N/A |
| `prompt` | El prompt corto a expandir, o la solicitud de edición cuando se conectan imágenes de referencia. Admite entrada multilínea y prompts dinámicos. | STRING | Sí | Texto cualquiera |
| `width` | Ancho de salida. Solo se utiliza su relación de aspecto, y solo cuando no hay imágenes de referencia conectadas. Sin ancho y alto, la pasada de leyenda elige el encuadre por sí misma. | INT | No | 16 a 16384 (paso: 16) |
| `height` | Alto de salida. Solo se utiliza su relación de aspecto, y solo cuando no hay imágenes de referencia conectadas. | INT | No | 16 a 16384 (paso: 16) |
| `seed` | La semilla utilizada para muestrear la leyenda (predeterminado: 0). | INT | Sí | 0 a 18446744073709551615 |
| `max_length` | Número máximo de tokens generados por pasada de leyenda (predeterminado: 2048). Entrada avanzada. | INT | Sí | 1 a 32768 |
| `temperature` | Temperatura de muestreo; 0 utiliza decodificación voraz (predeterminado: 0.7). Los valores predeterminados son la configuración de muestreo del LoRA. Entrada avanzada. | FLOAT | Sí | 0.0 a 2.0 (paso: 0.01) |
| `top_k` | Límite de muestreo top-k (predeterminado: 20). Entrada avanzada. | INT | Sí | 0 a 1000 |
| `top_p` | Límite de muestreo top-p (predeterminado: 0.8). Entrada avanzada. | FLOAT | Sí | 0.0 a 1.0 (paso: 0.01) |
| `images` | Imágenes de referencia ampliables; la primera es la imagen que se está editando y el orden coincide con la cadena ReferenceLatent. | AUTOGROW | No | 0 a 50 imágenes |

**Nota:** La relación de aspecto de `width` y `height` se reduce a su mínima expresión y se limita de 1:6 a 6:1, el rango en el que se entrenó el LoRA. Sin imágenes de referencia, el nodo consulta al modelo dos veces: una para un resumen estructurado en la relación de aspecto solicitada, y luego para la leyenda JSON, por lo que `max_length` se aplica a cada pasada.

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|------------------|-------------|---------------|
| `caption` | La leyenda JSON estructurada como una cadena de una sola línea. Sin imágenes de referencia, contiene `high_level_description` y `compositional_deconstruction`; con imágenes de referencia, contiene `instruction_caption` con las listas de cambios y de elementos que se mantienen igual. | STRING |

## Restricciones y limitaciones

- El nodo genera un error cuando el modelo no devuelve un JSON válido. Elija otra semilla o aumente `max_length`.
- Con imágenes de referencia, la relación de aspecto del lienzo objetivo que reporta el modelo no se lee: el tamaño de salida proviene del latent.
- Los cuadros delimitadores y otros campos de coordenadas se eliminan de la leyenda, y el texto sobre el objeto permanece como su propio elemento.

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/es.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
