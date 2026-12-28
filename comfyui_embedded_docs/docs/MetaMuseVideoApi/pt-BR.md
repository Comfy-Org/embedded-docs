# Meta Muse Video

O Meta Muse Video gera um vídeo com áudio a partir de um prompt de texto usando o modelo Muse Video da Meta. Imagens de referência e clipes de áudio são opcionais: uma única imagem de referência é usada como primeiro quadro, e o prompt pode se referir às entradas conectadas como @Image1, @Audio1 e assim por diante.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo` | Modelo a usar. | DYNAMIC_COMBO | Sim | `"muse-video-2.0"` |

Selecionar um modelo na lista exibe as configurações suportadas por esse modelo. O único modelo disponível é `muse-video-2.0`; suas configurações estão listadas abaixo.

### Entradas do muse-video-2.0

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `reference_images` | Até 20 imagens de referência. Uma única imagem é usada como primeiro quadro. Slot expansível: conecte imagens a `image_1` até `image_20`. | AUTOGROW | Sim | Até 20 imagens |
| `reference_audios` | Até 5 clipes de áudio de referência. Slot expansível: conecte clipes de áudio a `audio_1` até `audio_5`. | AUTOGROW | Sim | Até 5 clipes de áudio |
| `prompt` | Descreve o vídeo. Refira-se às entradas conectadas como @Image1, @Audio1, ..., numeradas na ordem de entrada (pelo menos 1 caractere). | STRING | Sim | Texto multilinha (pelo menos 1 caractere) |
| `ratio` | Proporção de aspecto do vídeo de saída. | COMBO | Sim | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Duração do vídeo de saída em segundos (padrão: 10). | INT | Sim | 4 a 30 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; a API não tem semente, portanto os resultados reais não são determinísticos independentemente deste valor (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Nota:** O prompt deve conter pelo menos um caractere. O parâmetro `seed` controla apenas quando o nó é executado novamente; ele não é enviado à API, portanto os resultados gerados não são determinísticos.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo gerado com áudio. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `a5a4706c27a9c39f4441c0017a294efdf8ee9354b6becf3234aa7964f8e6eda8`
