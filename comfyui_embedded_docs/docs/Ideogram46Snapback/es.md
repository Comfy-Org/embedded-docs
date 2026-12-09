# Ideogram 4.6 Snapback

El nodo Ideogram 4.6 Snapback restaura los píxeles que una edición no cambió desde la imagen de referencia, de modo que las áreas sin cambios no se desvíen tras ediciones repetidas. Las áreas cambiadas se detectan como una diferencia desenfocada por encima de `change_threshold` y se mezclan de nuevo con la edición mediante un borde con transición suave. Una edición generada al tamaño de referencia redondeado hacia abajo a múltiplos de 32 se redimensiona primero de nuevo al tamaño de referencia; las imágenes de cualquier otro tamaño pasan sin cambios.

## Entradas

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|---------------|-------------|-------|
| `image` | La edición decodificada. | IMAGE | Sí | N/A |
| `reference` | La imagen que se está editando, es decir, la primera referencia de la edición. | IMAGE | Sí | N/A |
| `mask` | Áreas que siempre conservan los píxeles editados. | MASK | No | N/A |
| `change_threshold` | Diferencia RGB media en la escala de 0 a 255, medida después del desenfoque, a partir de la cual un píxel se considera cambiado (predeterminado: 15.0). Entrada avanzada. | FLOAT | Sí | 0.0 a 255.0 (paso: 0.5) |
| `blur` | Sigma gaussiana, en píxeles, de la imagen de diferencia medida antes del umbral (predeterminado: 8.0). Entrada avanzada. | FLOAT | Sí | 0.0 a 64.0 (paso: 0.5) |
| `feather` | Ancho en píxeles de la transición desde las áreas cambiadas de vuelta a la referencia (predeterminado: 60.0). Entrada avanzada. | FLOAT | Sí | 0.0 a 512.0 (paso: 1.0) |
| `shade_match` | Desplaza los colores de la edición para que coincidan con la referencia justo fuera de las áreas cambiadas (predeterminado: True). Entrada avanzada. | BOOLEAN | Sí | True<br>False |

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|------------------|-------------|---------------|
| `image` | La imagen editada con los píxeles sin cambios restaurados desde la referencia. | IMAGE |

## Restricciones y limitaciones

- Cuando ningún píxel supera el umbral y no hay ninguna máscara conectada, se devuelve la referencia sin cambios.
- La coincidencia de tonos necesita más de 50 píxeles en el anillo alrededor de las áreas cambiadas; las regiones de cambio más pequeñas se mezclan sin el desplazamiento de color.
- La primera imagen del lote de referencia se usa para cada imagen del lote, y las máscaras se emparejan por índice, reutilizándose la última máscara para las imágenes adicionales.

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/es.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
