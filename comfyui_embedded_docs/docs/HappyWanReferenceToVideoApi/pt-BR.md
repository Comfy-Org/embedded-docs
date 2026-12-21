# HappyWan Referência para Vídeo

Este nó gera um vídeo a partir de um prompt de texto, além de imagens, vídeos e áudios de referência opcionais, usando o modelo HappyWan. A mídia de referência pode ser combinada livremente e mencionada no prompt como `@Image1`, `@Video1` e `@Audio1`, para que o modelo possa transportar um personagem, um estilo ou uma trilha sonora das suas referências para o novo clipe.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `modelo` | A variante do modelo HappyWan a ser usada. `happywan-prime` é a variante de maior fidelidade e tem preço mais alto. | DYNAMIC_COMBO | Sim | `"happywan"`<br>`"happywan-prime"` |

### Entradas do happywan e happywan-prime

Ambas as variantes do modelo expõem o mesmo conjunto de parâmetros, exceto `resolution`: `happywan-prime` também oferece `"4K"` e `"4K HDR"`, e `"4K HDR"` renderiza uma saída HDR.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `prompt` | Descreve o vídeo. Refira-se à mídia de referência conectada como `@Image1`, `@Video1`, `@Audio1`, numeradas por tipo na ordem de entrada. Pode ser deixado vazio. | STRING | Sim | Até 25000 caracteres |
| `resolution` | Resolução de saída. (padrão: `"720P"`) | COMBO | Sim | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Proporção de aspecto da saída. Com `"adaptive"`, a forma da saída é derivada das imagens e vídeos de referência conectados, e é 16:9 quando nenhum deles está conectado; referências apenas de áudio não alteram a forma. | COMBO | Sim | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Duração da saída em segundos. Com `"auto"`, o modelo escolhe a duração, de até 45 segundos. (padrão: `"5"`) | COMBO | Sim | `"auto"`<br>`"2"` até `"45"` (segundos inteiros) |
| `audio` | Define se o vídeo de saída contém uma faixa de áudio. (padrão: true) | BOOLEAN | Sim | true<br>false |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |
| `watermark` | Define se deve ser adicionada uma marca d'água gerada por IA ao resultado. Opção avançada. (padrão: false) | BOOLEAN | Sim | true<br>false |

### Entradas de referência

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `reference_images` | Slot expansível: conecte até 50 imagens de referência. As referências são numeradas como image1 a image50 na ordem de entrada. | IMAGE | Não | 0 a 50 imagens |
| `reference_videos` | Slot expansível: conecte até 10 vídeos de referência. As referências são numeradas como video1 a video10 na ordem de entrada. | VIDEO | Não | 0 a 10 vídeos |
| `reference_audios` | Slot expansível: conecte até 10 clipes de áudio de referência. As referências são numeradas como audio1 a audio10 na ordem de entrada. | AUDIO | Não | 0 a 10 clipes de áudio |

**Restrições:**

- Forneça um prompt ou pelo menos uma entrada de referência; caso contrário, o nó lançará um erro.
- As tags de referência no prompt devem corresponder às entradas conectadas. Por exemplo, `@Image1` é a primeira imagem de referência conectada e `@Video2` é o segundo vídeo de referência conectado; as tags são numeradas separadamente por tipo na ordem de entrada, e uma tag que aponta além do número de entradas conectadas é rejeitada.
- Cada imagem de referência deve conter exatamente uma imagem, não um lote, deve ter pelo menos 240×240 pixels e não deve ser mais extrema que 8:1 em nenhuma direção.
- Cada vídeo de referência deve ter de 2 a 45 segundos de duração, de 24 a 60 fps, de 240 a 4096 pixels em cada lado e no máximo 8:1 em qualquer direção. O nó o recodifica para H.264 MP4 antes do upload, e essa cópia codificada deve permanecer abaixo de 200 MB, portanto um arquivo de origem com menos de 200 MB ainda pode ser rejeitado. A duração combinada de todos os vídeos de referência não deve exceder 45 segundos. Vídeos HDR (HDR ou HDR PQ) não são aceitos; conecte um vídeo SDR.
- Cada clipe de áudio de referência deve ter de 2 a 45 segundos de duração, e a duração combinada de todos os clipes de áudio de referência não deve exceder 45 segundos.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
| --- | --- | --- |
| `video` | O vídeo gerado. Inclui uma faixa de áudio quando `audio` está habilitado. | VIDEO |
| `último_quadro` | O quadro final do vídeo gerado, utilizável como primeiro quadro de uma tomada seguinte. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanReferenceToVideoApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `83789b49acec94bb46b7e6ecda7e89f638ed568d5c2cfa48576a0f96b57afbf3`
