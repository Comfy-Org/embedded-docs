# Hy3D 3.6: Image(s) to Model

Gere um modelo 3D texturizado a partir de uma ou mais imagens com Hunyuan3D 3.6 (Hy3D 3.6). Uma vista frontal é obrigatória, e até três vistas adicionais podem ser conectadas para melhorar o resultado.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagem` | Vista frontal do objeto. | IMAGE | Sim | - |
| `imagem esquerda` | Vista esquerda do objeto. Opcional. | IMAGE | Não | - |
| `imagem direita` | Vista direita do objeto. Opcional. | IMAGE | Não | - |
| `imagem traseira` | Vista traseira do objeto. Opcional. | IMAGE | Não | - |
| `contagem de faces` | Contagem de faces alvo aproximada; o resultado pode diferir. (padrão: 500000) | INT | Sim | 1000 a 2000000 |
| `tipo de geração` | O que o nó gera. `"Geometry"` retorna uma malha sem textura somente como GLB, que a saída OBJ também carrega. | DYNAMIC_COMBO | Sim | `"Normal"`<br>`"Geometry"` |
| `semente` | A seed controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de "Normal"

Estas entradas aparecem quando `generate_type` está definido como `"Normal"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Resolução das texturas geradas. (padrão: `"4k"`) | COMBO | Sim | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Gera mapas de material de renderização fisicamente baseada. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `bake_lighting` | Assa a iluminação e as sombras na textura. Desativado mantém cores base planas que são reiluminadas corretamente em aplicativos 3D. (padrão: False) | BOOLEAN | Sim | True<br>False |

**Restrições:**

* Cada imagem é redimensionada para no máximo 4900 pixels no lado maior antes do upload e ainda deve ter pelo menos 128 pixels em cada lado depois disso.
* Conectar qualquer um de `image_left`, `image_right` ou `image_back` alterna a solicitação para o modo multivisão.
* `face_count` é apenas um alvo aproximado; a malha retornada pode ter uma contagem de faces diferente.
* Com `generate_type` definido como `"Geometry"`, a saída GLB contém a malha e a saída OBJ carrega o mesmo arquivo GLB; as saídas de textura permanecem vazias.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `GLB` | O modelo gerado no formato GLB. | FILE3DGLB |
| `OBJ` | O modelo gerado em formato OBJ, com suas texturas. Para execuções somente de geometria, carrega o mesmo arquivo GLB. | FILE3DOBJ |
| `imagem de textura` | A textura de cor base. | IMAGE |
| `metálico` | O mapa metálico. Vazio para execuções apenas de geometria; uma imagem preta 1x1 quando um resultado OBJ não tem mapa metálico. | IMAGE |
| `normal` | O mapa normal. Vazio para execuções apenas de geometria; uma imagem preta 1x1 quando um resultado OBJ não tem mapa normal. | IMAGE |
| `rugosidade` | O mapa de rugosidade. Vazio para execuções apenas de geometria; uma imagem preta 1x1 quando um resultado OBJ não tem mapa de rugosidade. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `de674017776b7371d1cef882a787c361a7a71cd1d2b0592388c163738afa4710`
