# Gemini Nano Banana 3

Este nó gera ou edita imagens com o modelo Gemini Nano Banana 3 do Google por meio da API do Comfy. Envie um prompt de texto para criar uma nova imagem ou conecte até 14 imagens de referência para editá-las. A entrada `resolution` seleciona um tamanho de saída predefinido (1K, 2K, 4K ou 8K), cada um com sua própria proporção, ou um tamanho personalizado em pixels.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `images` | Imagens de referência opcionais para edição, até 14. Slot expansível: conecte `image_1` a `image_14`. | IMAGE | Não | 0 a 14 imagens |
| `prompt` | Prompt de texto que descreve a imagem a ser gerada ou as edições a serem aplicadas. Não deve ficar vazio. (padrão: vazio) | STRING | Sim | N/A |
| `resolution` | Predefinição de tamanho de saída. `1K`, `2K`, `4K` e `8K` expõem cada um uma entrada `aspect_ratio`; `custom` expõe `width` e `height`. (padrão: 1K) | DYNAMIC_COMBO | Sim | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `background` | Tratamento do plano de fundo. `transparent` retorna imagens com canal alfa; `auto` permite que o modelo decida. (padrão: auto) | COMBO | Sim | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `thinking_level` | Nível de pensamento que o modelo usa antes de responder. (padrão: MEDIUM) | COMBO | Sim | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `seed` | O modelo ignora a seed. Altere-a para executar o nó novamente com as mesmas entradas. (padrão: 42) | INT | Sim | 0 a 18446744073709551615 |
| `response_modalities` | Determina o formato da resposta. `IMAGE` retorna apenas imagens; `IMAGE+TEXT` retorna imagens e uma resposta de texto. Parâmetro avançado. | COMBO | Sim | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `system_prompt` | Instruções fundamentais que ditam o comportamento do modelo. O padrão é um prompt interno que sempre produz uma imagem. Parâmetro avançado. | STRING | Não | N/A |

### Entradas de resolução predefinida (1K, 2K, 4K, 8K)

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `aspect_ratio` | Proporção da saída. `auto` permite que o modelo escolha; em 2K e acima com imagens de entrada, ele usa a proporção da primeira imagem quando essa proporção está nesta lista; caso contrário, a saída segue o formato da entrada. (padrão: auto) | COMBO | Sim | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Entradas de resolução personalizada

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `width` | Largura da saída em pixels. (padrão: 1536) | INT | Sim | 512 a 5632 (passo 32) |
| `height` | Altura da saída em pixels. (padrão: 1024) | INT | Sim | 512 a 5632 (passo 32) |

**Observação:** Com a resolução `custom`, largura × altura não pode exceder 2048 × 2048 pixels, e a proporção não pode exceder 8:1. Tamanhos que violam qualquer um dos limites geram um erro.

**Observação:** No máximo 14 imagens de referência podem ser conectadas à entrada `images`; exceder esse limite gera um erro.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `images` | A imagem ou as imagens geradas ou editadas. Imagens do mesmo tamanho saem como um único lote; quando os tamanhos diferem, cada imagem sai separadamente e os nós seguintes são executados uma vez por imagem. | IMAGE |
| `text` | Texto retornado pelo modelo. Vazio quando nenhum texto é retornado, como quando `response_modalities` está definido como `IMAGE`. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/pt-BR.md)

---
**Source fingerprint (SHA-256):** `4d2036730548cc9c0cdd6d57a3db491c3efabb4884e2db0af33bc72cb3ab36c4`
