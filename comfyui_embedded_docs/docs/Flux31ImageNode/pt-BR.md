# FLUX 3.1 Image

FLUX 3.1 Image gera uma imagem a partir de um prompt com o FLUX 3.1 da Black Forest Labs, ou edita e combina até 10 imagens de referência. Refira-se às referências conectadas como imagem 1, imagem 2 e assim por diante, e às caixas de Create Bounding Boxes como `<box_1>`, `<box_2>`. A entrada `mode` permite priorizar custo ou qualidade, e uma máscara opcional restringe uma alteração a uma parte da imagem 1.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | O que gerar, ou a edição a fazer. Refira-se às imagens de referência conectadas como imagem 1, imagem 2 e assim por diante. (padrão: "") | STRING | Sim | 1 a 32768 caracteres |
| `images` | Slot expansível para imagens de referência; conecte até 10 no total, ou 9 quando uma máscara for usada. A máscara e "match image 1" se aplicam à imagem 1. | IMAGE | Não | 0 a 10 imagens |
| `mask` | As áreas brancas da imagem 1 podem mudar; as áreas pretas permanecem como estão. Deve ter a mesma proporção da imagem 1. | MASK | Não | - |
| `bounding_boxes` | Caixas opcionais do nó Create Bounding Boxes que posicionam objetos ou texto. As posições são relativas ao quadro de saída, e um clique coloca um objeto naquele ponto, com cerca de 10% do quadro. | ARRAY | Não | 0 a 32 caixas |
| `mode` | `quality` é melhor em texto, muitas referências e detalhes finos; `fast` custa menos. (padrão: "quality") | COMBO | Sim | `"fast"`<br>`"quality"` |
| `aspect_ratio` | `auto` escolhe uma proporção a partir do prompt ou segue uma única referência; `match image 1` mantém o enquadramento da imagem 1. (padrão: "auto") | COMBO | Sim | `"auto"`<br>`"match image 1"`<br>`"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"7:5"`<br>`"4:3"`<br>`"5:4"`<br>`"1:1"`<br>`"4:5"`<br>`"3:4"`<br>`"5:7"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `resolution` | Tamanho de saída: 1K é 1 megapixel, 1.5K 2 MP, 2K 4 MP, 2.5K 8 MP, 3.5K 12 MP e 4K 16 MP. `match image 1` mantém o tamanho da imagem 1, até 4K. (padrão: "2K") | COMBO | Sim | `"1K"`<br>`"1.5K"`<br>`"2K"`<br>`"2.5K"`<br>`"3.5K"`<br>`"4K"`<br>`"match image 1"` |
| `grounding` | Permite que o modelo pesquise na web por fatos e imagens de referência. `auto` pesquisa quando o prompt precisa, `force` sempre pesquisa e `off` nunca pesquisa. (padrão: "auto") | COMBO | Sim | `"off"`<br>`"auto"`<br>`"force"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 4294967295 |
| `safety_tolerance` | Tolerância de moderação; 0 é o mais rigoroso. (padrão: 4) | INT | Sim | 0 a 4 |

`safety_tolerance` é uma entrada avançada, e `seed` inclui os controles Control After Generate na interface.

As imagens de referência são enviadas antes de a requisição ser enviada. Um único slot pode conter um lote, e cada quadro de cada lote conta para o limite de 10 imagens.

"match image 1" e a máscara precisam de uma imagem 1 conectada. Com "match image 1", o enquadramento pode ser de no máximo 8:1, e usar essa opção para `resolution` exige que a imagem 1 tenha pelo menos 0,25 megapixels.

Com uma máscara conectada, conecte no máximo 9 imagens, mantenha `aspect_ratio` em `auto` ou `match image 1`, atribua à máscara a proporção da imagem 1 e espere um resultado não maior que três vezes a área da imagem 1.

O preço exibido depende de `mode` e `resolution`: de $0.02145 para `fast` em 1K a $0.1573 para `fast` em 4K, e de $0.0429 para `quality` em 1K a $0.4004 para `quality` em 4K.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `IMAGE` | A imagem gerada, baixada do resultado do FLUX 3.1. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `bea27cf5504ad071ca9607a92398e7c222541313736cbb33eaa57a3ddaea5553`
