# ByteDance Seed TTS 3.0

O nó ByteDance Seed TTS 3.0 converte texto em fala usando o serviço ByteDance Seed TTS 3.0. Ele oferece 538 vozes que podem falar 119 idiomas e dialetos e retorna a fala gerada junto com legendas SRT. Tags de direção escritas entre colchetes, como [laughs] ou [whispering], alteram a forma como as palavras que as seguem são pronunciadas.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texto` | O texto a ser falado, até 10.000 caracteres. Tags de direção entre colchetes, como `[excited]`, `[whispering]`, `[laughs]` ou `[sighs]`, alteram a entrega a partir de onde aparecem e nunca são lidas em voz alta. (padrão: "[happy] Welcome to ComfyUI! [laughs] Let's make something amazing together today.") | STRING | Sim | Até 10.000 caracteres |
| `voz` | A voz que lê o texto. Todas as vozes podem falar todos os idiomas. (padrão: "Ryan (Male, English, American)") | COMBO | Sim | 538 vozes integradas |
| `idioma` | Define o sotaque ou dialeto da fala; não traduz o texto. "auto" detecta o idioma a partir do texto. (padrão: "auto") | COMBO | Sim | "auto"<br>119 idiomas e dialetos |
| `velocidade` | Multiplicador da velocidade da fala. (padrão: 1.0) | FLOAT | Sim | 0.5 a 2.0 (passo 0.05) |
| `volume` | Multiplicador do volume de saída. (padrão: 1.0) | FLOAT | Sim | 0.5 a 2.0 (passo 0.05) |
| `tom` | Deslocamento de tom em semitons. (padrão: 0) | INT | Sim | -12 a 12 |
| `markdown_filter` | Remove a sintaxe Markdown, como # e **, para que não seja lida em voz alta. (padrão: true) | BOOLEAN | Sim | True<br>False |
| `seed` | A semente controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da semente. (padrão: 42) | INT | Sim | 0 a 2147483647 |

**Nota:** O texto deve conter algo para falar fora das tags. Texto composto apenas por tags falha com um erro, e texto com mais de 10.000 caracteres é rejeitado antes do envio da solicitação. A fala é retornada como áudio MP3 de 24 kHz. As legendas usam SRT com uma entrada por frase; elas ficam vazias para idiomas nos quais o serviço não fornece legendas e são descartadas quando as marcações de tempo retornadas terminam mais de cinco segundos antes do fim do áudio; com um intervalo menor, resta um SRT que cobre apenas a parte cronometrada. Se o serviço parar antes do fim do texto, o nó gera um erro solicitando que você divida o texto em partes menores. O preço exibido é baseado no número de caracteres em `text`.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `audio` | A fala gerada. | AUDIO |
| `subtitles` | Legendas SRT com uma entrada por frase, ou uma string vazia quando não há legendas disponíveis. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedTTS3/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3b06d701ffcf0f93ef329773c57713a7e5827e687fa88861549314e492db8ecf`
