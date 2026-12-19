# Edição de Vídeo HappyWan

Este nó edita um vídeo existente com instruções de texto usando o modelo HappyWan. Conecte o clipe a ser editado e descreva a alteração; imagens, vídeos e áudios de referência podem ser anexados como contexto extra e citados no prompt como `@Image1`, `@Video2` e `@Audio1`. A saída mantém a duração e a forma do vídeo de entrada.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dado | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `modelo` | A variante do modelo HappyWan a ser usada. `happywan-prime` é a variante de maior fidelidade e tem preço mais alto. | DYNAMIC_COMBO | Sim | `"happywan"`<br>`"happywan-prime"` |

### Entradas do happywan e do happywan-prime

Ambas as variantes de modelo expõem o mesmo conjunto de parâmetros, exceto `resolution`: `happywan-prime` também oferece `"4K"` e `"4K HDR"`, e `"4K HDR"` gera uma saída HDR.

| Parâmetro | Descrição | Tipo de dado | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `video` | O vídeo a ser editado. | VIDEO | Sim | 2 a 45 segundos, 24 a 60 fps, 240 a 4096 px por lado, no máximo 8:1, máx. 200 MB após codificação H.264 MP4 |
| `prompt` | Descreve a edição. O vídeo sendo editado é `@Video1`; refira-se a outras mídias conectadas como `@Image1`, `@Video2`, `@Audio1`. Pode ser deixado vazio. | STRING | Sim | Até 25000 caracteres |
| `resolution` | Resolução de saída. (padrão: `"720P"`) | COMBO | Sim | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `audio` | Se o vídeo de saída contém uma faixa de áudio. (padrão: true) | BOOLEAN | Sim | true<br>false |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |
| `watermark` | Se deve adicionar uma marca d'água gerada por IA ao resultado. Opção avançada. (padrão: false) | BOOLEAN | Sim | true<br>false |

### Entradas de referência

| Parâmetro | Descrição | Tipo de dado | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `reference_images` | Slot expansível: conecte até 50 imagens de referência. As referências são numeradas como image1 a image50 na ordem de entrada. | IMAGE | Não | 0 a 50 imagens |
| `reference_videos` | Slot expansível: conecte até 9 vídeos de referência extras. Eles são numerados como video2 a video10 porque o vídeo editado recebe a tag `@Video1`. | VIDEO | Não | 0 a 9 vídeos |
| `reference_audios` | Slot expansível: conecte até 10 clipes de áudio de referência. As referências são numeradas como audio1 a audio10 na ordem de entrada. | AUDIO | Não | 0 a 10 clipes de áudio |

**Restrições:**

- O vídeo sendo editado é sempre `@Video1` no prompt, e os vídeos de referência extras começam em `@Video2`.
- Cada imagem de referência deve conter exatamente uma imagem, não um lote, deve ter pelo menos 240×240 pixels e não deve ser mais extrema que 8:1 em nenhuma das direções.
- Cada vídeo de referência deve ter de 2 a 45 segundos, 24 a 60 fps, 240 a 4096 pixels em cada lado e no máximo 8:1 em qualquer direção. O nó o recodifica para H.264 MP4 antes do upload, e essa cópia codificada deve permanecer abaixo de 200 MB, portanto um arquivo de origem abaixo de 200 MB ainda pode ser rejeitado. A duração combinada do vídeo editado e de todos os vídeos de referência não deve exceder 45 segundos. Vídeos HDR (HDR ou HDR PQ) não são aceitos; conecte vídeos SDR.
- Cada clipe de áudio de referência deve ter de 2 a 45 segundos, e a duração combinada de todos os clipes de áudio de referência não deve exceder 45 segundos.
- A saída usa a proporção e a duração do vídeo de entrada; não há configuração para alterar nenhuma das duas.

## Saídas

| Nome da saída | Descrição | Tipo de dado |
| --- | --- | --- |
| `video` | O vídeo editado, com a mesma duração e forma da entrada. | VIDEO |
| `último_quadro` | O quadro final do vídeo editado, utilizável como primeiro quadro de um plano seguinte. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `1ed4e3b6e138d05d63977008a19964f2496dcadfc44304d17b3f5d5203426b37`
