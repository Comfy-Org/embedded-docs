# LTX Video Layout to Render

Renderize um layout 3D, como um render de argila ou um playblast de viewport, com a aparência de uma imagem de referência. O layout define a câmera, o movimento e a temporização; a imagem de aparência se torna o primeiro quadro. A saída mantém o tamanho, a taxa de quadros, a contagem de quadros e o áudio do vídeo de entrada.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dado | Obrigatório | Intervalo |
|-----------|-----------|--------------|-------------|-----------|
| `video` | O vídeo do layout. Deve rodar a 20 a 60 quadros por segundo, conter de 2 a 385 quadros e ter o lado maior de no máximo 1920 pixels e o lado menor de pelo menos 512 pixels. | VIDEO | Sim | — |
| `look` | O primeiro quadro do layout renderizado com a aparência final, por exemplo, com um modelo de edição de imagem. Ele é recortado centralmente para o vídeo, e uma aparência que mostra outra cena substitui o conteúdo do layout. Conecte exatamente uma imagem; um lote é rejeitado. | IMAGE | Sim | — |
| `keyframes` | Quantos outros quadros renderizados do layout devem ser fixados ao clipe. Selecionar uma contagem revela essa quantidade de pares `image_N` / `frame_N` abaixo. | DYNAMIC_COMBO | Sim | `"0"`<br>`"1"`<br>`"2"`<br>`"3"` |
| `prompt` | Descreva a renderização. A imagem de aparência conduz o resultado, então o padrão funciona quando corresponde ao layout. Objetos nomeados aqui podem aparecer mesmo que o layout não tenha nenhum. Não pode ficar vazio. (padrão: "Renderize o layout com a aparência da referência.") | STRING | Sim | 1 a 5000 caracteres |
| `seed` | A seed determina se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 4294967295 |

### Entradas de quadros-chave

Estas entradas aparecem quando pelo menos um quadro-chave é selecionado, nomeadas `image_1` / `frame_1` até `image_N` / `frame_N` para a contagem selecionada.

| Parâmetro | Descrição | Tipo de dado | Obrigatório | Intervalo |
|-----------|-----------|--------------|-------------|-----------|
| `image_N` | Um quadro do layout renderizado com a mesma aparência da imagem de aparência. Uma imagem estática que altera a aparência não é propagada para a renderização. Conecte exatamente uma imagem por quadro-chave; um lote é rejeitado. | IMAGE | Sim | — |
| `frame_N` | O quadro do layout a partir do qual esta imagem estática foi renderizada, contado a partir de 0, como na entrada `batch_index` de Get Image from Batch. Deve existir no vídeo. (padrão: 0) | INT | Sim | 0 a 384 |
| `strength` | O quão firmemente as imagens estáticas fixam seus quadros. Perto de 1, o clipe pode pular um quadro antes de uma imagem estática; abaixo de 0,5, uma imagem estática que difere da aparência pisca por alguns quadros. (padrão: 0.75) | FLOAT | Sim | 0.0 a 1.0 (passo: 0.05) |

**Nota:** Dois quadros-chave não podem usar o mesmo quadro. Um quadro-chave cuja proporção de aspecto difere do vídeo em mais de cerca de 1% é redimensionado para o tamanho do vídeo antes de ser enviado, então renderize a imagem estática com o enquadramento do clipe quando possível.

## Saídas

| Nome da saída | Descrição | Tipo de dado |
|---------------|-----------|--------------|
| `video` | O vídeo renderizado, com a aparência aplicada ao layout. Ele mantém o tamanho, a taxa de quadros, a contagem de quadros e o áudio do vídeo de entrada. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoLayoutToRender/pt-BR.md)

---
**Source fingerprint (SHA-256):** `55e7d51501dfe24b99b7069bcd0dc5ecbcbf75525a81d000ca0cc0b63b61d5cd`
