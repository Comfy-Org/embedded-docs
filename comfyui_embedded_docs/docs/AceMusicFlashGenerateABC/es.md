# ACE Music Flash Generate ABC

Crea una partitura de canción en notación ABC a partir de una descripción y una letra, junto con un plan YAML que describe el arreglo. La partitura y el plan se devuelven como texto editable, por lo que puedes leerlos, corregirlos o reescribirlos antes de que se renderice nada, y ambos se pueden conectar al nodo ACE Music Flash Generate Music. El modelo de lenguaje ACE Music v1 Flash escribe ambos, a menos que suministres tu propio plan, en cuyo caso solo se genera la partitura.

## Entradas

La selección de `plan_mode` determina si el plan lo escribe el modelo aquí o se toma del texto que suministres.

### Entradas comunes

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Cómo se produce el plan YAML: `generate` solicita al modelo de lenguaje que escriba un plan; `use supplied plan` toma el plan que escribas o conectes en su lugar. | DYNAMIC_COMBO | No | `"generate"`<br>`"use supplied plan"` |
| `clip` | El modelo CLIP de ACE Music Flash que tokeniza la descripción y la letra y decodifica la partitura y el plan generados. | CLIP | Sí | N/A |
| `caption` | Descripción de la música que se va a escribir; por ejemplo, género, estado de ánimo, instrumentos y tempo. Admite entrada multilínea y prompts dinámicos. | STRING | Sí | Texto cualquiera |
| `lyrics` | La letra a la que se le pondrá música. Admite entrada multilínea y prompts dinámicos. | STRING | Sí | Texto cualquiera |
| `duration` | Duración de la canción en segundos (predeterminado: 30). | FLOAT | Sí | 0.08 a 600 (paso 0.04) |
| `seed` | La semilla aleatoria que controla la generación (predeterminado: 0). | INT | Sí | 0 a 18446744073709551615 |
| `max_abc_tokens` | Número máximo de tokens en la partitura ABC generada (predeterminado: 8192). Ajuste avanzado. | INT | Sí | 1 a 8192 |
| `abc_temperature` | Temperatura de muestreo para la etapa de la partitura. Los valores más bajos producen una partitura más predecible (predeterminado: 0.7). Ajuste avanzado opcional. | FLOAT | No | 0.05 a 2.0 (paso 0.05) |
| `abc_top_k` | Número de tokens de mayor probabilidad que conserva la etapa de la partitura (predeterminado: 30). Ajuste avanzado opcional. | INT | No | 1 a 1000 |
| `abc_top_p` | Probabilidad de muestreo por núcleo para la etapa de la partitura (predeterminado: 0.9). Ajuste avanzado opcional. | FLOAT | No | 0.01 a 1.0 (paso 0.01) |
| `abc_repetition_penalty` | Penalización por repetición aplicada por la etapa de la partitura (predeterminado: 1.005). Ajuste avanzado opcional. | FLOAT | No | 1.0 a 2.0 (paso 0.005) |
| `abc_penalty_window` | Número de tokens recientes que se comprueban en busca de repetición en la etapa de la partitura (predeterminado: 100). Cero desactiva la penalización. Ajuste avanzado opcional. | INT | No | 0 a 100 |
| `loop_depth` | Número de pasadas por las capas compartidas del modelo de lenguaje para cada token generado (predeterminado: 2). Ajuste avanzado opcional. | INT | No | 1 a 20 |

### Entradas de generación del plan

Estas entradas aparecen cuando `plan_mode` se establece en `generate`.

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura de muestreo para la etapa del plan (predeterminado: 1.0). | FLOAT | No | 0.05 a 2.0 (paso 0.05) |
| `plan_top_k` | Número de tokens de mayor probabilidad que conserva la etapa del plan (predeterminado: 30). | INT | No | 1 a 1000 |
| `plan_top_p` | Probabilidad de muestreo por núcleo para la etapa del plan (predeterminado: 0.9). | FLOAT | No | 0.01 a 1.0 (paso 0.01) |
| `plan_repetition_penalty` | Penalización por repetición aplicada por la etapa del plan (predeterminado: 1.0). | FLOAT | No | 1.0 a 2.0 (paso 0.005) |
| `plan_penalty_window` | Número de tokens recientes que se comprueban en busca de repetición en la etapa del plan (predeterminado: 0). Cero desactiva la penalización. | INT | No | 0 a 100 |

### Entradas de uso del plan suministrado

Estas entradas aparecen cuando `plan_mode` se establece en `use supplied plan`.

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|-----------|----------|-------|
| `plan` | El plan YAML que se va a usar. Escríbelo como YAML de estilo bloque, porque un mapeo de flujo de una sola línea falla una vez que se agrega la línea `duration:`; o conecta la salida `plan` de un nodo ACE Music Flash Generate ABC separado, ya que conectar la propia salida de este nodo crea un ciclo de dependencia. Déjalo vacío y el modelo escribirá un plan en su lugar. La entrada `duration` reemplaza cualquier línea `duration:` del plan (predeterminado: vacío). | STRING | No | Texto multilínea |

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|-------------|-------------|-----------|
| `abc` | La partitura generada en notación ABC. Edítala o conéctala a la entrada `abc` de ACE Music Flash Generate Music. | STRING |
| `plan` | El plan usado para la canción, con su línea `duration:` establecida en la `duration` de este nodo. En el modo `generate`, o cuando un plan suministrado está vacío, lo escribe el modelo de lenguaje; de lo contrario, es el plan que suministraste. | STRING |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/es.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
