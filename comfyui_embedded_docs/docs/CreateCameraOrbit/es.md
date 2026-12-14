# Crear órbita de cámara

Construye un rig de cámaras alrededor del objetivo de la primera cámara: un plato giratorio de forma predeterminada, un barrido inclinado cuando se establece `pitch`, y, opcionalmente, vistas directamente hacia abajo y hacia arriba. Conecta una malla en lugar de una cámara para orbitar una cámara frontal que la encuadra. Render Mesh renderiza una imagen por cámara y Bake Texture From Views las proyecta de vuelta sobre la malla.

## Entradas

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
| --- | --- | --- | --- | --- |
| `camera_info` | Primera cámara de la órbita. Una lista de cámaras orbita cada cámara que contiene. Una malla parte de una cámara frontal que la encuadra. | LOAD3D_CAMERA / MESH | Sí | - |
| `cantidad` | Cámaras espaciadas uniformemente a lo largo del barrido. Predeterminado: 4. | INT | Sí | 1 a 64 |
| `yaw` | Giro total alrededor del objetivo, en la dirección yaw de Create Camera Info. Los giros completos se detienen un paso antes de la primera cámara; los demás barridos terminan en la última cámara. Predeterminado: 360.0. | FLOAT | Sí | -720.0 a 720.0 (paso 1.0) |
| `pitch` | Inclinación total sobre el objetivo, positiva al ascender como el pitch de Create Camera Info; más allá de 90, las cámaras pasan por encima. Los giros completos forman un bucle como `yaw`. Predeterminado: 0.0. | FLOAT | Sí | -720.0 a 720.0 (paso 1.0) |
| `polos` | Vistas que miran directamente hacia abajo y/o hacia arriba al objetivo, añadidas después de la órbita. La parte superior de su imagen apunta en sentido opuesto a la cámara de entrada. Predeterminado: `"none"`. | DYNAMIC_COMBO | Sí | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Giro desde la cámara de entrada hasta la primera cámara de la órbita, en la dirección yaw de Create Camera Info. Predeterminado: 0.0. | FLOAT | No | -360.0 a 360.0 (paso 1.0) |
| `start_pitch` | Inclinación desde la cámara de entrada hasta la primera cámara de la órbita, positiva al ascender como el pitch de Create Camera Info. Predeterminado: 0.0. | FLOAT | No | -360.0 a 360.0 (paso 1.0) |

### Entradas de tilted top and bottom

Disponible cuando `poles` está establecido en `"tilted top and bottom"`.

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
| --- | --- | --- | --- | --- |
| `tilt` | Grados que el par se inclina desde las direcciones directamente hacia abajo y hacia arriba: el superior hacia la cámara de entrada, el inferior alejándose de ella. Predeterminado: 45.0. | FLOAT | Sí | -90.0 a 90.0 (paso 1.0) |

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
| --- | --- | --- |
| `camera_info` | La lista de cámaras del rig, en el orden de la órbita seguido de las vistas de los polos. | LOAD3D_CAMERA |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/es.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
