# Google Gemini Text to Dialog

O Google Gemini Text to Dialog transforma um roteiro de duas pessoas em uma única faixa de diálogo com os modelos TTS Gemini 3.8 do Google. Cada linha de `text` é um turno, escrita como `Name: text`, com os nomes dos locutores definidos abaixo, e um estilo entre parênteses após o nome substitui o estilo daquele locutor apenas naquela linha. Cada um dos dois locutores recebe sua própria voz, escolhida de um grupo de idiomas que lista as vozes pelo sotaque nativo. O nó retorna um único arquivo de áudio contendo toda a conversa.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | O modelo de conversão de texto em fala do Gemini. O Flash-Lite é mais rápido e mais barato, mas pode pular o final de textos longos em chinês ou japonês e ler incorretamente longas listas de números. (padrão: `"gemini-3.8-flash-tts"`) | COMBO | Sim | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | O roteiro, com uma linha por turno no formato `Name: text`, usando os dois nomes de locutor abaixo. Um estilo entre parênteses após o nome, como em `Mara (whispering): text`, aplica-se somente àquela linha; uma linha sem nome continua o turno anterior. (padrão: uma amostra de duas linhas com Speaker 1 e Speaker 2) | STRING | Sim | 1 a 5000 caracteres |
| `speaker_1_name` | O nome que marca o primeiro locutor em `text`. Ele não pode ser vazio nem conter `:`, `(` ou `)`. (padrão: `"Speaker 1"`) | STRING | Sim | Qualquer texto de 1 a 5000 caracteres sem `:`, `(` ou `)` |
| `speaker_1_language` | Agrupa as vozes do primeiro locutor por sotaque nativo; selecionar um grupo revela um seletor `voice`. (padrão: `"English (US)"`) | DYNAMIC_COMBO | Sim | 53 grupos de sotaque, ex.: `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_1_style` | O estilo aplicado a cada linha do primeiro locutor, a menos que a linha defina o próprio estilo. Deixe vazio para a fala natural da voz. (padrão: vazio) | STRING | Não | Qualquer texto |
| `speaker_2_name` | O nome que marca o segundo locutor em `text`. Ele deve ser diferente de `speaker_1_name`, não pode ser vazio e não pode conter `:`, `(` ou `)`. (padrão: `"Speaker 2"`) | STRING | Sim | Qualquer texto de 1 a 5000 caracteres sem `:`, `(` ou `)` |
| `speaker_2_language` | Agrupa as vozes do segundo locutor por sotaque nativo; selecionar um grupo revela um seletor `voice`. (padrão: `"English (US)"`) | DYNAMIC_COMBO | Sim | 53 grupos de sotaque, ex.: `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_2_style` | O estilo aplicado a cada linha do segundo locutor, a menos que a linha defina o próprio estilo. Deixe vazio para a fala natural da voz. (padrão: vazio) | STRING | Não | Qualquer texto |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de voz

O grupo de idiomas de cada locutor abre um seletor:

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `voice` | A voz usada para aquele locutor, listada com seu gênero e um tom descrito em uma palavra, por exemplo `Charon (male, informative)`. Qualquer voz pode ler outros idiomas, então o grupo define apenas o sotaque no qual a voz foi gravada. (padrão: `"Kore (female, firm)"` para o locutor 1, `"Charon (male, informative)"` para o locutor 2) | COMBO | Sim | Todas as vozes do grupo selecionado |

**Nota:** Cada linha não vazia deve começar com um dos dois nomes de locutor, ou sem nome algum para continuar o turno anterior; um roteiro que começa sem um nome é rejeitado. O texto deve conter pelo menos uma linha após um nome; textos com mais de 5.000 caracteres são rejeitados, e os dois nomes devem ser diferentes, ignorando maiúsculas e minúsculas.

**Nota:** Um estilo por linha, como `Mara (dry): text`, prevalece sobre a entrada `style` daquele locutor somente para aquela linha; linhas sem um estilo entre parênteses usam o `style` do locutor. Voz e estilo pertencem ao locutor, não ao turno, portanto ambos os locutores mantêm sua voz em todo o roteiro.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `audio` | O diálogo gerado como um único arquivo de áudio. | AUDIO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToDialog/pt-BR.md)

---
**Source fingerprint (SHA-256):** `172df277fd1b994cc1d5c20a0250b772136622d6c82967cc7ce0467b0c59a0fa`
