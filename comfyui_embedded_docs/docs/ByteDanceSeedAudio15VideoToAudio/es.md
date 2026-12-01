# ByteDance Seed Audio 1.5 Video to Audio

Dale voz a un video con ByteDance Seed Audio 1.5: habla sincronizada con la imagen, con ambiente, efectos de sonido y música que coincidan. Clona hasta 6 voces a partir de clips o usa una voz preestablecida. El nodo devuelve el video con su nueva banda sonora, la banda sonora por separado y los subtítulos.

## Entradas

### Entradas comunes

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `video` | Video al que se le pondrá voz, de 4 segundos a 6 minutos. Los videos mayores de 1920x1080 se reducen, y el video de salida mantiene ese tamaño. | VIDEO | Sí | 4 segundos a 6 minutos |
| `prompt` | Escribe entre comillas las palabras exactas que se deben pronunciar; el modelo rechaza las indicaciones sin palabras habladas. Describe las voces, la emoción y los sonidos fuera de las comillas, y haz referencia a los clips de voz como `@Audio1`, `@Audio2`, ... en el orden de los sockets. En un video en el que alguien habla, escribe lo que dice esa persona; esa persona conserva su propia voz. El audio tiene la misma duración que el video. | STRING | Sí | 1 a 6 minutos |
| `reference_mode` | Cómo se condiciona la voz: `"text only"` describe todo en el prompt, `"voice clips"` clona hasta 6 clips y `"preset voice"` usa una voz integrada. | DYNAMIC_COMBO | Sí | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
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
| `preset_voice` | Voz integrada que lee el prompt. Las etiquetas `@AudioN` no se usan como referencias en este modo. | COMBO | Sí | Voces preestablecidas integradas (primera opción seleccionada por defecto) |

**Restricciones:**

* El video debe durar entre 4 segundos y 6 minutos. Los videos mayores de 1920x1080 se reducen antes de subirse, y el video devuelto mantiene ese tamaño menor.
* El prompt debe contener las palabras que se van a pronunciar; de lo contrario, el modelo informa que no se encontró habla.
* En el modo `"voice clips"`, se pueden conectar hasta 6 clips y solo se usan los primeros 30 segundos de cada clip.

## Salidas

| Nombre de salida | Descripción | Tipo de dato |
|------------------|-------------|--------------|
| `VIDEO` | El video de entrada con la banda sonora generada. | VIDEO |
| `AUDIO` | La banda sonora generada por separado: habla, ambiente, efectos y música. | AUDIO |
| `subtitles` | Subtítulos del habla generada, en formato SRT. | STRING |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/es.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
