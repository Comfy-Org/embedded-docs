# ByteDance Seed Audio 1.5

Genera voz hablada, diálogos con múltiples hablantes y canciones con letra usando ByteDance Seed Audio 1.5, junto con el ambiente, los efectos de sonido y la música que los rodean, a partir de un único prompt. Clona hasta 6 voces a partir de clips, usa una voz preestablecida o deja que una imagen de personaje elija la voz. Hasta 6 minutos de audio por ejecución.

## Entradas

### Entradas comunes

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `prompt` | Escribe entre comillas las palabras exactas que se deben hablar o cantar; el modelo rechaza los prompts sin palabras habladas, por lo que los prompts que solo contienen efectos de sonido o música fallan. Describe las voces, la emoción y los sonidos fuera de las comillas, y haz referencia a los clips de voz como `@Audio1`, `@Audio2`, ... en el orden de los sockets. Para una duración fija, usa marcas de tiempo como `[0.0s:5.0s]` o indica qué ocupa el resto; de lo contrario, el modelo podría balbucear. Hasta 6 minutos. | STRING | Sí | 1 a 6 minutos |
| `reference_mode` | Cómo se condiciona la voz: `"text only"` describe todo en el prompt, `"voice clips"` clona hasta 6 clips, `"preset voice"` usa una voz integrada y `"character image"` permite que el modelo elija una voz que se ajuste a una imagen. | DYNAMIC_COMBO | Sí | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Acelera (positivo) o ralentiza (negativo) el habla final. (predeterminado: 0) | INT | Sí | -50 a 100 |
| `pitch_rate` | Desplazamiento de tono en semitonos. (predeterminado: 0) | INT | Sí | -12 a 12 |
| `seed` | La semilla controla si el nodo debe volver a ejecutarse; los resultados no son deterministas independientemente de la semilla. (predeterminado: 42) | INT | Sí | 0 a 2147483647 |

### Entradas de "voice clips"

Estas entradas aparecen cuando `reference_mode` se establece en `"voice clips"`.

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `voices` | Voces que se van a clonar, a las que se hace referencia como `@Audio1`, `@Audio2`, ... en el prompt, en el orden de los sockets. Se usan los primeros 30 segundos de cada clip. | AUTOGROW | Sí | 1 a 6 clips |

### Entradas de "preset voice"

Estas entradas aparecen cuando `reference_mode` se establece en `"preset voice"`.

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `preset_voice` | Voz integrada que lee el prompt. Todo el prompt se pronuncia con esta voz y las etiquetas `@AudioN` no se usan como referencias. | COMBO | Sí | Voces preestablecidas integradas (la primera opción se selecciona de forma predeterminada) |

### Entradas de "character image"

Estas entradas aparecen cuando `reference_mode` se establece en `"character image"`.

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `image` | Una imagen de personaje; el modelo elige una voz que se ajuste a ella. | IMAGE | Sí | - |

**Restricciones:**

* El prompt debe contener las palabras que se van a hablar. El modelo rechaza un prompt que solo contenga efectos de sonido o música.
* En el modo `"voice clips"`, los clips se asignan en el orden de los sockets y se hace referencia a ellos como `@Audio1`, `@Audio2`, ... en el prompt. Solo se usan los primeros 30 segundos de cada clip y se pueden conectar hasta 6 clips.
* En el modo `"character image"`, conecta exactamente una imagen; reemplaza los clips de voz y las voces preestablecidas.

## Salidas

| Nombre de salida | Descripción | Tipo de dato |
|------------------|-------------|--------------|
| `AUDIO` | El audio generado: habla, diálogo o una canción con su ambiente, efectos y música. | AUDIO |
| `subtitles` | Subtítulos para el contenido hablado, en formato SRT. | STRING |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/es.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
