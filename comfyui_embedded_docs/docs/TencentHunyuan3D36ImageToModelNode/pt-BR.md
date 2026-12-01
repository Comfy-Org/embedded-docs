# Hy3D 3.6: Image(s) to Model

Gere um modelo 3D texturizado a partir de uma ou mais imagens com o Hunyuan3D 3.6 (Hy3D 3.6). Uma vista frontal é obrigatória e é possível conectar até três vistas adicionais para melhorar o resultado.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | Vista frontal do sujeito. | IMAGE | Sim | - |
| `image_left` | Vista esquerda do sujeito. Opcional. | IMAGE | Não | - |
| `image_right` | Vista direita do sujeito. Opcional. | IMAGE | Não | - |
| `image_back` | Vista traseira do sujeito. Opcional. | IMAGE | Não | - |
| `face_count` | Contagem alvo aproximada de faces; o resultado pode ser diferente. (padrão: 500000) | INT | Sim | 1000 a 2000000 |
| `generate_type` | O que o nó gera. `"Geometry"` retorna uma malha sem textura apenas como GLB. | DYNAMIC_COMBO | Sim | `"Normal"`<br>`"Geometry"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas "Normal"

Essas entradas aparecem quando `generate_type` está definido como `"Normal"`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Resolução das texturas geradas. (padrão: `"4k"`) | COMBO | Sim | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Gera mapas de material com renderização fisicamente baseada. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `bake_lighting` | Assa a iluminação e as sombras na textura. Desligado mantém cores base chapadas que são reiluminadas corretamente em aplicativos 3D. (padrão: False) | BOOLEAN | Sim | True<br>False |

**Restrições:**

* Toda imagem conectada deve ter pelo menos 128 pixels em cada lado.
* As imagens são reduzidas para no máximo 4900 pixels no lado maior antes do upload.
* Conectar qualquer um de `image_left`, `image_right` ou `image_back` muda a requisição para o modo multivista.
* `face_count` é apenas um alvo aproximado; o serviço pode retornar uma malha com uma contagem diferente.
* Com `generate_type` definido como `"Geometry"`, apenas a saída GLB é preenchida; as saídas OBJ e de textura permanecem vazias.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `GLB` | O modelo gerado no formato GLB. | FILE3DGLB |
| `OBJ` | O modelo gerado no formato OBJ, com suas texturas. Vazio para execuções somente de geometria. | FILE3DOBJ |
| `texture_image` | A textura de cor base. | IMAGE |
| `metallic` | O mapa metálico. | IMAGE |
| `normal` | O mapa de normais. | IMAGE |
| `roughness` | O mapa de rugosidade. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
