# ByteDance Seed Audio 1.5

Gere fala, diálogo com vários falantes e músicas com letras com o ByteDance Seed Audio 1.5, junto com ambiência, efeitos sonoros e música ao redor deles, a partir de um único prompt. Clone até 6 vozes a partir de clipes, use uma voz predefinida ou deixe uma imagem de personagem escolher a voz. Até 6 minutos de áudio por execução.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Escreva as palavras exatas a serem faladas ou cantadas entre aspas; o modelo rejeita prompts sem palavras faladas, então prompts apenas com efeitos sonoros ou música falham. Descreva vozes, emoção e sons fora das aspas e refira-se aos clipes de voz como `@Audio1`, `@Audio2`, ... na ordem dos sockets. Para um comprimento definido, use timestamps como `[0.0s:5.0s]` ou diga o que preenche o restante; caso contrário, o modelo pode balbuciar. Até 6 minutos. | STRING | Sim | Até 6 minutos de áudio |
| `reference_mode` | Como a voz é condicionada: `"text only"` descreve tudo no prompt, `"voice clips"` clona até 6 clipes, `"preset voice"` usa uma voz integrada, e `"character image"` permite que o modelo escolha uma voz que combine com uma imagem. | DYNAMIC_COMBO | Sim | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Acelera (positivo) ou desacelera (negativo) a fala finalizada. (padrão: 0) | INT | Sim | -50 a 100 |
| `pitch_rate` | Deslocamento de tom em semitons. (padrão: 0) | INT | Sim | -12 a 12 |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de "voice clips"

Estas entradas aparecem quando `reference_mode` está definido como `"voice clips"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `voices` | Vozes a clonar, referidas como `@Audio1`, `@Audio2`, ... no prompt, na ordem dos sockets. Apenas o primeiro canal e os primeiros 30 segundos de cada clipe são usados; um clipe com menos de 2 segundos é preenchido até 2 segundos. | AUTOGROW | Sim | 1 a 6 clipes |

### Entradas de "preset voice"

Estas entradas aparecem quando `reference_mode` está definido como `"preset voice"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | Voz integrada que lê as linhas entre aspas no prompt. As tags `@AudioN` não são usadas como referências neste modo. | COMBO | Sim | Vozes predefinidas integradas (primeira opção selecionada por padrão) |

### Entradas de "character image"

Estas entradas aparecem quando `reference_mode` está definido como `"character image"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | Uma imagem de personagem; o modelo escolhe uma voz que combine com ela. | IMAGE | Sim | - |

**Restrições:**

* O prompt deve conter as palavras a serem faladas. Um prompt apenas com efeitos sonoros ou música é rejeitado pelo modelo.
* No modo `"voice clips"`, os clipes são atribuídos na ordem dos sockets e referidos como `@Audio1`, `@Audio2`, ... no prompt. Apenas os primeiros 30 segundos de cada clipe são usados, e até 6 clipes podem ser conectados.
* No modo `"character image"`, conecte exatamente uma imagem; ela substitui clipes de voz e vozes predefinidas.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `AUDIO` | O áudio gerado: fala, diálogo ou uma música com sua ambiência, efeitos e música. | AUDIO |
| `subtitles` | Legendas para o conteúdo falado, em formato SRT. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
