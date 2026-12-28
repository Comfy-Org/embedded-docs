# Edição de vídeo Meta Muse

Meta Muse Video Edit edita ou segue vídeos existentes guiado por um prompt de texto, usando o modelo Meta Muse Video. Imagens de referência e clipes de áudio são opcionais, e o prompt pode se referir a entradas conectadas como @Video1, @Image1, @Audio1 e assim por diante.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `modelo` | Modelo a usar. | DYNAMIC_COMBO | Sim | `"muse-video-2.0"` |

Selecionar um modelo na lista mostra as configurações que aquele modelo suporta. O único modelo disponível é `muse-video-2.0`; suas configurações estão listadas abaixo.

### Entradas do muse-video-2.0

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `reference_videos` | 1 a 5 vídeos para editar ou seguir. Nomeie o que será editado como @Video1, @Video2, ...; vídeos que o prompt não nomeia são todos usados em ordem. Cobrado por segundo de vídeo de entrada. Slot expansível: conecte vídeos de `video_1` até `video_5`. | AUTOGROW | Sim | 1 a 5 vídeos |
| `reference_images` | Até 20 imagens de referência. Uma única imagem é usada como primeiro quadro. Slot expansível: conecte imagens de `image_1` até `image_20`. | AUTOGROW | Sim | Até 20 imagens |
| `reference_audios` | Até 5 clipes de áudio de referência. Slot expansível: conecte clipes de áudio de `audio_1` até `audio_5`. | AUTOGROW | Sim | Até 5 clipes de áudio |
| `prompt` | Descreve o vídeo. Refira-se a entradas conectadas como @Image1, @Video1, @Audio1, ..., numeradas na ordem de entrada (pelo menos 1 caractere). | STRING | Sim | Texto multilinha (pelo menos 1 caractere) |
| `ratio` | Proporção do vídeo de saída. | COMBO | Sim | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Comprimento do vídeo de saída em segundos (padrão: 10). | INT | Sim | 4 a 30 |
| `seed` | Semente para determinar se o nó deve ser reexecutado; a API não tem semente, então os resultados reais são não determinísticos independentemente deste valor (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Nota:** Cada vídeo de entrada deve ter 24 fps, pelo menos 4 segundos de duração, no máximo 50 MB quando codificado em MP4, e um destes tamanhos: 1280x720, 720x1280, 960x720, 720x960, 720x720 ou 1680x720. Os vídeos de entrada juntos devem durar no máximo 30 segundos. O prompt deve conter pelo menos um caractere.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `VIDEO` | O vídeo editado ou gerado com áudio. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoEditApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `cc824af2ee7d98d903b56e68d0a739e193b4929b3e49739ef4604b95282a1cb6`
