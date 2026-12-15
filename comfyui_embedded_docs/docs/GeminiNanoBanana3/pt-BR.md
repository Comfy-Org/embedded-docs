# Gemini Nano Banana 3

Este nó gera ou edita imagens com o modelo Gemini Nano Banana 3 do Google por meio da Comfy API. Envie um prompt de texto para criar uma nova imagem ou conecte até 14 imagens de referência e uma máscara opcional para editá-las. A entrada `resolution` seleciona um tamanho de saída predefinido (1K, 2K, 4K ou 8K), cada um com sua própria proporção, ou um tamanho personalizado em pixels.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagens` | Imagens de referência opcionais para editar, até 14. Slot expansível: conecte `image_1` até `image_14`. | IMAGE | Não | 0 a 14 imagens |
| `mask` | Pinte em branco o que deve mudar na imagem 1, incluindo sombras, e descreva apenas essa mudança. Cinza acima de 50% conta como branco, portanto bordas suaves não têm efeito, e a edição pode se misturar um pouco além da borda. A saída mantém o tamanho da imagem 1, redimensionado para o intervalo de 512 x 512 a 2048 x 2048, se necessário; `resolution` é ignorado. | MASK | Não | - |
| `prompt` | Prompt de texto descrevendo a imagem a ser gerada ou as edições a serem aplicadas. Não deve estar vazio. (padrão: vazio) | STRING | Sim | N/A |
| `resolução` | Predefinição de tamanho de saída. `1K`, `2K`, `4K` e `8K` expõem cada um uma entrada `aspect_ratio`; `custom` expõe `width` e `height`. (padrão: 1K) | DYNAMIC_COMBO | Sim | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `plano de fundo` | Tratamento do fundo. `transparent` retorna imagens com canal alfa; `auto` permite que o modelo decida. (padrão: auto) | COMBO | Sim | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `nível de raciocínio` | Nível de raciocínio que o modelo usa antes de responder. (padrão: MEDIUM) | COMBO | Sim | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `semente` | O modelo ignora a semente. Altere-a para executar o nó novamente com as mesmas entradas. (padrão: 42) | INT | Sim | 0 a 18446744073709551615 |
| `modalidades de resposta` | Determina o formato da resposta. `IMAGE` retorna apenas imagens; `IMAGE+TEXT` retorna imagens e uma resposta de texto. Parâmetro avançado. | COMBO | Sim | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `prompt do sistema` | Instruções fundamentais que determinam o comportamento do modelo. O padrão é um prompt integrado que sempre produz uma imagem. Não é enviado com uma máscara: as edições com máscara do Google não aceitam um prompt de sistema. Parâmetro avançado. | STRING | Não | N/A |
| `input_detail` | Quanto detalhe o modelo lê de cada imagem de entrada. Raramente altera os resultados; níveis mais altos custam um pouco mais. `auto` usa o padrão do Google (`high`). Com uma máscara, a imagem 1 sempre usa o padrão. (padrão: `"auto"`) | COMBO | Não | `"auto"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"ultra_high"` |

### Entradas de resolução predefinida (1K, 2K, 4K, 8K)

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `aspect_ratio` | Proporção da saída. `auto` permite que o modelo escolha; em 2K e acima, com imagens de entrada, ele usa a proporção da primeira imagem quando essa proporção está nesta lista; caso contrário, a saída segue o formato da entrada. (padrão: auto) | COMBO | Sim | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Entradas de resolução personalizada

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `width` | Largura da saída em pixels. (padrão: 1536) | INT | Sim | 512 a 5632 (passo 32) |
| `height` | Altura da saída em pixels. (padrão: 1024) | INT | Sim | 512 a 5632 (passo 32) |

**Nota:** Com a resolução `custom`, largura × altura não deve exceder 2048 × 2048 pixels, e a proporção não deve exceder 8:1. Tamanhos que violarem qualquer um dos limites geram um erro.

**Nota:** No máximo 14 imagens de referência podem ser conectadas à entrada `images`; exceder esse limite gera um erro.

## Saídas

| Nome de saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `imagens` | A imagem ou imagens geradas ou editadas. Imagens do mesmo tamanho saem como um único lote; quando os tamanhos diferem, cada imagem sai separadamente e os próximos nós são executados uma vez por imagem. | IMAGE |
| `texto` | Texto retornado pelo modelo. Vazio quando nenhum texto é retornado, como quando `response_modalities` está definido como `IMAGE`. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3600c4450625dc3daae922ad6431267389772269441e08307e62b374fc4cfe0c`
