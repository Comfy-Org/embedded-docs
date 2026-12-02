# ByteDance Seed Audio 1.5 Video to Audio

Dê voz a um vídeo com o ByteDance Seed Audio 1.5: fala sincronizada com a imagem, com ambiência, efeitos sonoros e música correspondentes. Clone até 6 vozes a partir de clipes ou use uma voz predefinida. O nó retorna o vídeo com sua nova trilha sonora, a trilha sonora isolada e as legendas.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `video` | Vídeo para receber voz, de 4 segundos a 6 minutos. Vídeos maiores que 1920x1080 são reduzidos, e o vídeo de saída mantém esse tamanho. | VIDEO | Sim | 4 segundos a 6 minutos |
| `prompt` | Escreva as palavras exatas a serem faladas entre aspas; o modelo recusa prompts sem palavras faladas. Descreva vozes, emoção e sons fora das aspas, e refira-se aos clipes de voz como `@Audio1`, `@Audio2`, ... na ordem dos sockets. Em um vídeo onde alguém fala, escreva o que essa pessoa diz: `"text only"` mantém a voz dessa pessoa quando o vídeo tem fala audível, `"voice clips"` clona as vozes que você conectar, e `"preset voice"` lê as falas na voz selecionada. O áudio tem a mesma duração do vídeo. | STRING | Sim | - |
| `reference_mode` | Como a voz é condicionada: `"text only"` descreve tudo no prompt, `"voice clips"` clona até 6 clipes, e `"preset voice"` usa uma voz integrada. | DYNAMIC_COMBO | Sim | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Deslocamento de tom em semitons. (padrão: 0) | INT | Sim | -12 a 12 |
| `seed` | A seed controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de "voice clips"

Estas entradas aparecem quando `reference_mode` está definido como `"voice clips"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `voices` | Vozes a clonar, referidas como `@Audio1`, `@Audio2`, ... no prompt, na ordem dos sockets. Apenas o primeiro canal e os primeiros 30 segundos de cada clipe são usados; um clipe menor que 2 segundos é preenchido até 2 segundos. | AUTOGROW | Sim | 1 a 6 clipes |

### Entradas de "preset voice"

Estas entradas aparecem quando `reference_mode` está definido como `"preset voice"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | Voz integrada que lê o prompt. As tags `@AudioN` não são usadas como referências neste modo. | COMBO | Sim | Vozes predefinidas integradas (primeira opção selecionada por padrão) |

**Restrições:**

* O vídeo deve ter entre 4 segundos e 6 minutos de duração. Vídeos maiores que 1920x1080 são reduzidos antes do upload, e o vídeo retornado mantém esse tamanho menor.
* O prompt deve conter as palavras a serem faladas, caso contrário o modelo informa que nenhuma fala foi encontrada.
* No modo `"voice clips"`, até 6 clipes podem ser conectados e apenas os primeiros 30 segundos de cada clipe são usados.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo de entrada com a trilha sonora gerada. | VIDEO |
| `AUDIO` | A trilha sonora gerada isoladamente: fala, ambiência, efeitos e música. | AUDIO |
| `subtitles` | Legendas para a fala gerada, no formato SRT. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/pt-BR.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
