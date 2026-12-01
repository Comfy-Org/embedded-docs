# Hy3D 3.6: Image(s) to Model

Gere um modelo 3D texturizado a partir de uma ou mais imagens com Hunyuan3D 3.6 (Hy3D 3.6). Uma vista frontal é obrigatória, e até três vistas adicionais podem ser conectadas para melhorar o resultado.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | Vista frontal do objeto. | IMAGE | Sim | - |
| `image_left` | Vista esquerda do objeto. Opcional. | IMAGE | Não | - |
| `image_right` | Vista direita do objeto. Opcional. | IMAGE | Não | - |
| `image_back` | Vista traseira do objeto. Opcional. | IMAGE | Não | - |
| `face_count` | Contagem aproximada de faces desejada; o resultado pode diferir. (padrão: 500000) | INT | Sim | 1000 a 2000000 |
| `generate_type` | O que o nó gera. `"Geometry"` retorna uma malha sem textura somente como GLB. | DYNAMIC_COMBO | Sim | `"Normal"`<br>`"Geometry"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas "Normal"

Estas entradas aparecem quando `generate_type` está definido como `"Normal"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Resolução das texturas geradas. (padrão: `"4k"`) | COMBO | Sim | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Gerar mapas de material de renderização baseada em física. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `bake_lighting` | Incorpora iluminação e sombras à textura. Desativado mantém cores base planas que recebem iluminação corretamente em aplicativos 3D. (padrão: False) | BOOLEAN | Sim | True<br>False |

**Restrições:**

* Cada imagem é reduzida para no máximo 4900 pixels no lado maior antes do upload e ainda deve ter pelo menos 128 pixels em cada lado depois disso.
* Conectar qualquer uma de `image_left`, `image_right` ou `image_back` alterna a solicitação para o modo multivista.
* `face_count` é apenas um alvo aproximado; a malha retornada pode ter uma contagem de faces diferente.
* Com `generate_type` definido como `"Geometry"`, apenas a saída GLB é preenchida; as saídas OBJ e de textura permanecem vazias.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `GLB` | O modelo gerado no formato GLB. | FILE3DGLB |
| `OBJ` | O modelo gerado no formato OBJ, com suas texturas. Vazio para execuções somente de geometria. | FILE3DOBJ |
| `texture_image` | A textura de cor base. | IMAGE |
| `metallic` | O mapa metálico. Uma imagem 1x1 preta quando o resultado não tiver esse mapa. | IMAGE |
| `normal` | O mapa normal. Uma imagem 1x1 preta quando o resultado não tiver esse mapa. | IMAGE |
| `roughness` | O mapa de rugosidade. Uma imagem 1x1 preta quando o resultado não tiver esse mapa. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
