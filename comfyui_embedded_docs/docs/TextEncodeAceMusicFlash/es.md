# ACE Music Flash Generate Music

Convierte una descripción y una letra en condicionamiento de audio para el modelo ACE Music v1 Flash, generando tokens de música a partir del texto e informando cuántos segundos de audio cubren esos tokens. El condicionamiento y la duración devuelta alimentan la ruta de muestreo: conecta `seconds` a Empty ACE Music Flash Latent Audio para que el latente vacío coincida con la música generada.

## Entradas

Seleccionar un `plan_mode` determina si el plan de arreglo lo escribe el modelo aquí o se toma del texto que proporciones.

### Entradas comunes

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Cómo se produce el plan YAML: `generate` solicita al modelo de lenguaje que escriba un plan; `use supplied plan` toma el plan que escribas o conectes en su lugar. | DYNAMIC_COMBO | No | `"generate"`<br>`"use supplied plan"` |
| `clip` | El modelo CLIP de ACE Music Flash que tokeniza la descripción, la letra y la partitura, y codifica los tokens de música generados. | CLIP | Sí | N/A |
| `caption` | Descripción de la música a generar, por ejemplo, género, estado de ánimo, instrumentos y tempo. Admite entrada multilínea y prompts dinámicos. | STRING | Sí | Texto cualquiera |
| `lyrics` | La letra que se va a cantar. Admite entrada multilínea y prompts dinámicos. | STRING | Sí | Texto cualquiera |
| `duration` | Duración máxima en segundos. La canción puede terminar antes (predeterminado: 30). | FLOAT | Sí | 0.08 a 600 (paso: 0.04) |
| `seed` | La semilla aleatoria que controla la generación (predeterminado: 0). | INT | Sí | 0 a 18446744073709551615 |
| `use_abc` | Genera una partitura aquí si la entrada ABC está vacía (predeterminado: False). Configuración avanzada. | BOOLEAN | Sí | True<br>False |
| `abc` | Conecta la partitura desde Generate ABC, pega una partitura o déjala vacía. Con `use_abc` activado, una entrada vacía hace que el nodo genere una partitura aquí; con `use_abc` desactivado, una entrada vacía produce música sin partitura (predeterminado: vacío). | STRING | No | Texto multilínea |
| `music_temperature` | Temperatura de muestreo para la etapa de música. Los valores más bajos producen una música más predecible (predeterminado: 1.0). Configuración avanzada opcional. | FLOAT | No | 0.05 a 2.0 (paso: 0.05) |
| `music_top_k` | Número de tokens de mayor probabilidad que conserva la etapa de música (predeterminado: 100). Configuración avanzada opcional. | INT | No | 1 a 1000 |
| `music_top_p` | Probabilidad de muestreo de núcleo para la etapa de música (predeterminado: 0.95). Configuración avanzada opcional. | FLOAT | No | 0.01 a 1.0 (paso: 0.01) |
| `music_repetition_penalty` | Penalización por repetición aplicada por la etapa de música (predeterminado: 1.2). Configuración avanzada opcional. | FLOAT | No | 1.0 a 2.0 (paso: 0.005) |
| `music_penalty_window` | Número de tokens recientes revisados en busca de repetición en la etapa de música (predeterminado: 50). Cero desactiva la penalización. Configuración avanzada opcional. | INT | No | 0 a 100 |
| `abc_temperature` | Temperatura de muestreo para la etapa de partitura, usada cuando se genera una partitura aquí (predeterminado: 0.7). Configuración avanzada opcional. | FLOAT | No | 0.05 a 2.0 (paso: 0.05) |
| `abc_top_k` | Número de tokens de mayor probabilidad que conserva la etapa de partitura (predeterminado: 30). Configuración avanzada opcional. | INT | No | 1 a 1000 |
| `abc_top_p` | Probabilidad de muestreo de núcleo para la etapa de partitura (predeterminado: 0.9). Configuración avanzada opcional. | FLOAT | No | 0.01 a 1.0 (paso: 0.01) |
| `abc_repetition_penalty` | Penalización por repetición aplicada por la etapa de partitura (predeterminado: 1.005). Configuración avanzada opcional. | FLOAT | No | 1.0 a 2.0 (paso: 0.005) |
| `abc_penalty_window` | Número de tokens recientes revisados en busca de repetición en la etapa de partitura (predeterminado: 100). Cero desactiva la penalización. Configuración avanzada opcional. | INT | No | 0 a 100 |
| `loop_depth` | Número de pasadas por las capas compartidas del modelo de lenguaje para cada token generado (predeterminado: 2). Configuración avanzada opcional. | INT | No | 1 a 20 |

### Entradas de generación del plan

Estas entradas aparecen cuando `plan_mode` se establece en `generate`.

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura de muestreo para la etapa del plan (predeterminado: 1.0). | FLOAT | No | 0.05 a 2.0 (paso: 0.05) |
| `plan_top_k` | Número de tokens de mayor probabilidad que conserva la etapa del plan (predeterminado: 30). | INT | No | 1 a 1000 |
| `plan_top_p` | Probabilidad de muestreo de núcleo para la etapa del plan (predeterminado: 0.9). | FLOAT | No | 0.01 a 1.0 (paso: 0.01) |
| `plan_repetition_penalty` | Penalización por repetición aplicada por la etapa del plan (predeterminado: 1.0). | FLOAT | No | 1.0 a 2.0 (paso: 0.005) |
| `plan_penalty_window` | Número de tokens recientes revisados en busca de repetición en la etapa del plan (predeterminado: 0). Cero desactiva la penalización. | INT | No | 0 a 100 |

### Entradas de uso del plan proporcionado

Estas entradas aparecen cuando `plan_mode` se establece en `use supplied plan`.

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|-----------|----------|-------|
| `plan` | El plan YAML a usar. Escribe uno o conecta la salida `plan` de ACE Music Flash Generate ABC. Déjalo vacío y el modelo escribirá un plan en su lugar. La entrada `duration` reemplaza cualquier línea `duration:` del plan, tanto si el plan se proporciona como si se genera (predeterminado: vacío). | STRING | No | Texto multilínea |

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|-------------|-------------|-----------|
| `CONDITIONING` | El condicionamiento de audio que contiene los tokens de música generados para el modelo. | CONDITIONING |
| `seconds` | Duración de la música generada en segundos, calculada a partir del número de códigos de audio generados. | FLOAT |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/es.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
