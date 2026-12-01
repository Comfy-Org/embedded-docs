# Hy3D 3.6: Image(s) to Model

Genera un modelo 3D texturizado a partir de una o más imágenes con Hunyuan3D 3.6 (Hy3D 3.6). Se requiere una vista frontal y se pueden conectar hasta tres vistas más para mejorar el resultado.

## Entradas

### Entradas comunes

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|---------------|-------------|-------|
| `image` | Vista frontal del sujeto. | IMAGE | Sí | - |
| `image_left` | Vista izquierda del sujeto. Opcional. | IMAGE | No | - |
| `image_right` | Vista derecha del sujeto. Opcional. | IMAGE | No | - |
| `image_back` | Vista trasera del sujeto. Opcional. | IMAGE | No | - |
| `face_count` | Cantidad objetivo aproximada de caras; el resultado puede diferir. (predeterminado: 500000) | INT | Sí | 1000 a 2000000 |
| `generate_type` | Qué genera el nodo. `"Geometry"` devuelve una malla sin texturizar solo como GLB. | DYNAMIC_COMBO | Sí | `"Normal"`<br>`"Geometry"` |
| `seed` | La semilla controla si el nodo debe volver a ejecutarse; los resultados no son deterministas independientemente de la semilla. (predeterminado: 42) | INT | Sí | 0 a 2147483647 |

### Entradas de "Normal"

Estas entradas aparecen cuando `generate_type` se establece en `"Normal"`.

| Parámetro | Descripción | Tipo de datos | Obligatorio | Rango |
|-----------|-------------|---------------|-------------|-------|
| `texture_resolution` | Resolución de las texturas generadas. (predeterminado: `"4k"`) | COMBO | Sí | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Genera mapas de material de renderizado basado en físicas. (predeterminado: False) | BOOLEAN | Sí | True<br>False |
| `bake_lighting` | Hornea la iluminación y las sombras en la textura. Desactivado mantiene colores base planos que se vuelven a iluminar correctamente en aplicaciones 3D. (predeterminado: False) | BOOLEAN | Sí | True<br>False |

**Restricciones:**

* Cada imagen se reduce a un máximo de 4900 píxeles en el lado largo antes de la carga y, después, aún debe tener al menos 128 píxeles en cada lado.
* Conectar cualquiera de `image_left`, `image_right` o `image_back` cambia la solicitud al modo multivista.
* `face_count` es solo un objetivo aproximado; la malla devuelta puede tener una cantidad de caras diferente.
* Con `generate_type` establecido en `"Geometry"`, solo se rellena la salida GLB; las salidas OBJ y de textura permanecen vacías.

## Salidas

| Nombre de salida | Descripción | Tipo de datos |
|------------------|-------------|---------------|
| `GLB` | El modelo generado en formato GLB. | FILE3DGLB |
| `OBJ` | El modelo generado en formato OBJ, con sus texturas. Vacío para ejecuciones solo de geometría. | FILE3DOBJ |
| `texture_image` | La textura de color base. | IMAGE |
| `metallic` | El mapa metálico. Una imagen negra de 1x1 cuando el resultado no tiene ninguno. | IMAGE |
| `normal` | El mapa de normales. Una imagen negra de 1x1 cuando el resultado no tiene ninguno. | IMAGE |
| `roughness` | El mapa de rugosidad. Una imagen negra de 1x1 cuando el resultado no tiene ninguno. | IMAGE |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/es.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
