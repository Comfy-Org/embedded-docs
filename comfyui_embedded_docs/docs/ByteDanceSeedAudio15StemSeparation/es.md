# ByteDance Seed Audio 1.5 Stem Separation

Divide el audio en una pista de voces, una pista de efectos de sonido y una pista de música con ByteDance Seed Audio 1.5. Funciona mejor con diálogos, películas y videos; el filtro de contenido de ByteDance suele rechazar las canciones.

## Entradas

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|---------------|-------------|-------|
| `audio` | Audio que se va a separar, de 2 segundos a 6 minutos. Solo se usa el primer canal de una entrada multicanal. | AUDIO | Sí | 2 segundos a 6 minutos |
| `seed` | La semilla controla si el nodo debe volver a ejecutarse; los resultados no son deterministas independientemente de la semilla. (predeterminado: 42) | INT | Sí | 0 a 2147483647 |

**Restricciones:**

* El audio debe durar entre 2 segundos y 6 minutos.
* El audio multicanal se mezcla a su primer canal antes de la carga.
* El nodo se detiene con un error cuando el servicio devuelve menos de tres pistas, lo que ocurre cuando el filtro de contenido rechaza la entrada, por ejemplo, en muchas canciones.

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|------------------|-------------|---------------|
| `vocals` | La pista aislada de voz (habla o canto). | AUDIO |
| `effects` | La pista aislada de efectos de sonido. | AUDIO |
| `music` | La pista aislada de música de fondo. | AUDIO |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/es.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
