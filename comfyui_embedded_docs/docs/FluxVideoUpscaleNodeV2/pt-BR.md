# Ampliação de Vídeo Flux V2

Flux Video Upscale V2 amplia um vídeo com o FLUX Video Upscaler V2, seja para um tamanho de quadro fixo de 1080p, 2K ou 4K, ou por 1 a 5 vezes. O modo criativo restaura e inventa detalhes finos, o que é adequado para filmagens geradas; o modo preciso aprimora a origem sem alterá-la, o que é adequado para rostos, produtos e filmagens reais. O clipe é enviado, o job BFL é consultado e o vídeo finalizado retorna na taxa de quadros da origem, até 30 fps (60 fps se torna 30 fps).

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `vídeo` | Clipe de origem de até 60 segundos com proporção de aspecto entre 1:4 e 4:1; clipes de até 61 segundos são cortados em 60. A saída mantém a taxa de quadros da origem, até 30 fps (60 fps se torna 30 fps), e é limitada a cerca de 14,4 megapixels por quadro. | VIDEO | Sim | Duração de até 60 segundos; proporção de aspecto entre 1:4 e 4:1 |
| `resolução_alvo` | Tamanho da saída. `"1080p"`, `"2K"` e `"4K"` ajustam o resultado dentro de 1920x1080, 2560x1440 ou 3840x2160 pixels, rotacionados para clipes em retrato; `"by factor"` usa `upscale_factor` em vez disso. Uma origem pequena demais para preencher o destino no fator máximo (5x no modo criativo, 3x no modo preciso) sai menor. | DYNAMIC_COMBO | Sim | `"2K"`<br>`"4K"`<br>`"1080p"`<br>`"by factor"` |
| `modo` | `"creative"` restaura e inventa detalhes finos, melhor para filmagens geradas, texturas e cenários. `"precise"` aprimora a origem sem alterá-la, para rostos, produtos e filmagens reais. (padrão: `"creative"`) | COMBO | Sim | `"creative"`<br>`"precise"` |
| `prompt` | Descrição opcional do clipe em frases completas que direciona o detalhe aprimorado; o modo criativo ignora frases de três palavras ou menos. Deixe vazio para um aumento neutro. (padrão: vazio) | STRING | Sim | Texto multilinha |
| `redução_automática` | Reduz a escala de origens grandes demais em vez de rejeitá-las: acima de 2560x1440 pixels em área, ou acima da resolução de destino. A proporção de aspecto é preservada. (padrão: true) | BOOLEAN | Sim | true<br>false |
| `tolerância_de_segurança` | Tolerância de moderação, 0 é o mais rigoroso. (padrão: 2, parâmetro avançado) | INT | Sim | 0 a 4 |
| `semente` | A seed controla se o nó deve ser reexecutado; o FLUX escolhe sua própria seed, então os resultados reais são não determinísticos independentemente deste valor. (padrão: 42) | INT | Sim | 0 a 4294967295 |

### Entradas de by factor

Estas entradas aparecem quando `target_resolution` está definido como `"by factor"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `upscale_factor` | Tamanho da saída em relação à origem: até 5x no modo criativo e 3x no modo preciso; 1x refina o clipe sem ampliá-lo. O limite por quadro de cerca de 14,4 megapixels limita o fator: uma origem 720p atinge cerca de 3,9x. (padrão: 2.0) | FLOAT | Sim | 1.0 a 5.0 (passo: 0.1) |

Um tamanho de destino é aplicado como um fator de ampliação limitado ao máximo do modo (5x no modo criativo, 3x no modo preciso), então uma origem pequena demais para preencher a caixa nesse fator sai menor, e uma origem maior que o destino é reduzida primeiro. Com `auto_downscale` desligado, o nó para com um erro em vez de reduzir. A saída mantém a taxa de quadros da origem, até 30 fps (60 fps se torna 30 fps), e é limitada a cerca de 14,4 megapixels por quadro, então origens muito grandes podem ser ampliadas por menos que o fator solicitado. Cada lado da saída deve ter pelo menos 130 pixels de comprimento.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O clipe de vídeo ampliado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNodeV2/pt-BR.md)

---
**Source fingerprint (SHA-256):** `da388adcfa1bac33bde892d633b79bc920679c929f8ae8c4789d7241a9b34ab1`
