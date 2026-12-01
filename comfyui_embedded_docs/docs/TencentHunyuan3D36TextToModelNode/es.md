# Hy3D 3.6: Text to Model

Genera un modelo 3D con textura a partir de un prompt de texto con Hunyuan3D 3.6 (Hy3D 3.6). Elige un estilo y un presupuesto de caras y, opcionalmente, devuelve una malla solo de geometría sin textura.

## Entradas

### Entradas comunes

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `prompt` | Descripción textual del modelo a generar. Hasta 1024 caracteres. | STRING | Sí | 1 a 1024 caracteres |
| `style` | Estilo del modelo generado. `qinghuaci` es porcelana azul y blanca. (predeterminado: `"none"`) | COMBO | Sí | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | Cantidad aproximada de caras objetivo; el resultado puede variar. (predeterminado: 500000) | INT | Sí | 1000 a 2000000 |
| `generate_type` | Qué genera el nodo. `"Geometry"` devuelve una malla sin textura solo en formato GLB. | DYNAMIC_COMBO | Sí | `"Normal"`<br>`"Geometry"` |
| `seed` | La semilla controla si el nodo debe volver a ejecutarse; los resultados no son deterministas independientemente de la semilla. (predeterminado: 42) | INT | Sí | 0 a 2147483647 |

### Entradas de "Normal"

Estas entradas aparecen cuando `generate_type` se establece en `"Normal"`.

| Parámetro | Descripción | Tipo de dato | Obligatorio | Rango |
|-----------|-------------|--------------|-------------|-------|
| `texture_resolution` | Resolución de las texturas generadas. (predeterminado: `"4k"`) | COMBO | Sí | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Genera mapas de materiales con renderizado basado en física. (predeterminado: False) | BOOLEAN | Sí | True<br>False |
| `bake_lighting` | Integra la iluminación y las sombras en la textura. Desactivado mantiene colores base planos que se vuelven a iluminar correctamente en aplicaciones 3D. (predeterminado: False) | BOOLEAN | Sí | True<br>False |

**Restricciones:**

* El prompt debe contener al menos 1 carácter y como máximo 1024 caracteres.
* `face_count` es solo un objetivo aproximado; la malla devuelta puede tener una cantidad de caras diferente.
* Con `generate_type` establecido en `"Geometry"`, solo se completa la salida GLB; las salidas OBJ y de textura permanecen vacías.

## Salidas

| Nombre de salida | Descripción | Tipo de dato |
|------------------|-------------|--------------|
| `GLB` | El modelo generado en formato GLB. | FILE3DGLB |
| `OBJ` | El modelo generado en formato OBJ. Las texturas llegan a través de las salidas de textura independientes, y la salida está vacía en ejecuciones de solo geometría. | FILE3DOBJ |
| `texture_image` | La textura de color base. | IMAGE |
| `metallic` | El mapa metálico. Una imagen de 1x1 en negro cuando el resultado no incluye ninguno. | IMAGE |
| `normal` | El mapa de normales. Una imagen de 1x1 en negro cuando el resultado no incluye ninguno. | IMAGE |
| `roughness` | El mapa de rugosidad. Una imagen de 1x1 en negro cuando el resultado no incluye ninguno. | IMAGE |

> Esta documentación fue generada por IA. Si encuentra algún error o tiene sugerencias de mejora, ¡no dude en contribuir! [Editar en GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/es.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
