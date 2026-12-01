# Hy3D 3.6: Text to Model

Gere um modelo 3D texturizado a partir de um prompt de texto com Hunyuan3D 3.6 (Hy3D 3.6). Escolha um estilo e um orçamento de faces e, opcionalmente, retorne uma malha somente de geometria, sem textura.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Descrição textual do modelo a ser gerado. Até 1024 caracteres. | STRING | Sim | 1 a 1024 caracteres |
| `style` | Estilo do modelo gerado. `qinghuaci` é porcelana azul e branca. (padrão: `"none"`) | COMBO | Sim | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | Contagem alvo aproximada de faces; o resultado pode ser diferente. (padrão: 500000) | INT | Sim | 1000 a 2000000 |
| `generate_type` | O que o nó gera. `"Geometry"` retorna uma malha sem textura apenas como GLB. | DYNAMIC_COMBO | Sim | `"Normal"`<br>`"Geometry"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas "Normal"

Estas entradas aparecem quando `generate_type` está definido como `"Normal"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Resolução das texturas geradas. (padrão: `"4k"`) | COMBO | Sim | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Gera mapas de material de renderização baseada em física. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `bake_lighting` | Grava a iluminação e as sombras na textura. Desativado mantém cores base planas que recebem iluminação corretamente em aplicativos 3D. (padrão: False) | BOOLEAN | Sim | True<br>False |

**Restrições:**

* O prompt deve conter pelo menos 1 caractere e no máximo 1024 caracteres.
* `face_count` é apenas um alvo aproximado; a malha retornada pode ter uma contagem de faces diferente.
* Com `generate_type` definido como `"Geometry"`, somente a saída GLB é preenchida; as saídas OBJ e de textura permanecem vazias.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `GLB` | O modelo gerado no formato GLB. | FILE3DGLB |
| `OBJ` | O modelo gerado no formato OBJ. As texturas chegam pelas saídas de textura separadas, e a saída fica vazia em execuções somente de geometria. | FILE3DOBJ |
| `texture_image` | A textura de cor base. | IMAGE |
| `metallic` | O mapa metálico. Uma imagem preta 1x1 quando o resultado não possui esse mapa. | IMAGE |
| `normal` | O mapa normal. Uma imagem preta 1x1 quando o resultado não possui esse mapa. | IMAGE |
| `roughness` | O mapa de rugosidade. Uma imagem preta 1x1 quando o resultado não possui esse mapa. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
