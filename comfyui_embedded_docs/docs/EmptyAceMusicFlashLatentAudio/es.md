# Empty ACE Music Flash Latent Audio

Crea un latent de audio vacío para el modelo ACE Music v1 Flash, dimensionado para el número de segundos solicitado. Conéctelo donde se espera un latent para que el muestreador y el decodificador trabajen sobre un lienzo que coincida con la duración de la música producida por ACE Music Flash Generate Music.

## Entradas

| Parámetro | Descripción | Tipo de datos | Requerido | Rango |
|-----------|-------------|---------------|-----------|-------|
| `seconds` | Duración del latent de audio en segundos (predeterminado: 30). | FLOAT | Sí | 0.04 a 600 (paso 0.04) |
| `batch_size` | Número de muestras latentes en el lote (predeterminado: 1). | INT | Sí | 1 a 4096 |

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|------------------|-------------|---------------|
| `LATENT` | El latent de audio vacío, con 128 canales y un frame por cada 1/25 de segundo de audio. | LATENT |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/es.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
