# LTX Video Shot Edit

LTX Video Shot Edit é um nó de API que edita um plano a partir de quadros editados. Você conecta um clipe e uma ou mais imagens fixas extraídas dele com a alteração já aplicada, e o LTX propaga essa alteração por todo o clipe: recolorir, remover, substituir, adicionar, reiluminar ou restilizar. A saída mantém a taxa de quadros, a contagem de quadros e o áudio do vídeo de entrada, e o tamanho acompanha a entrada, exceto que uma largura ou altura ímpar é completada com um pixel.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `video` | O clipe a ser editado. Deve rodar a 20 a 30 quadros por segundo, conter no máximo 241 quadros e ter no máximo 1920x1080 em qualquer orientação. | VIDEO | Sim | — |
| `stills` | Quantas imagens fixas editadas fixar ao clipe. Uma imagem fixa no quadro 0 é suficiente para um plano contínuo; adicione uma logo após cada corte e uma onde um movimento panorâmico revelar novo conteúdo. Selecionar uma contagem revela essa quantidade de pares `image_N` / `frame_N` abaixo. | DYNAMIC_COMBO | Sim | `"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"6"`<br>`"7"`<br>`"8"`<br>`"9"`<br>`"10"` |
| `prompt` | Descreva a edição. As imagens fixas conduzem o resultado, então o padrão funciona quando elas mostram a edição. Não deve estar vazio. (padrão: "Apply the edit.") | STRING | Sim | 1 a 5000 caracteres |
| `edit_strength` | Com que firmeza a edição se mantém ao longo do clipe. Abaixo de cerca de 0.85, a edição desvanece de volta em direção à origem; aumente quando uma reiluminação ou uma restilização desvanecer. (padrão: 1.0) | FLOAT | Sim | 0.5 a 1.5 (passo 0.05) |
| `seed` | A seed determina se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 4294967295 |

### Entradas de imagens fixas

Estas entradas aparecem uma vez por imagem fixa, nomeadas `image_1` / `frame_1` até `image_N` / `frame_N` para a contagem selecionada.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image_N` | Um quadro do vídeo com a edição aplicada. Mostre todas as edições em cada imagem fixa. Conecte exatamente uma imagem por imagem fixa; um lote de imagens é rejeitado. | IMAGE | Sim | — |
| `frame_N` | O quadro do vídeo a partir do qual esta imagem fixa foi criada, contado a partir de 0, como na entrada `batch_index` de Get Image from Batch. Deve existir no vídeo. (padrão: 0) | INT | Sim | 0 a 240 |

**Nota:** Cada quadro deve ser um quadro que o vídeo realmente contém, e duas imagens fixas não podem usar o mesmo quadro. Imagens fixas cuja proporção difere do vídeo em mais de cerca de 1% são redimensionadas para o tamanho do vídeo antes de serem enviadas; portanto, quando possível, aplique a edição em uma imagem fixa que já corresponda ao enquadramento do clipe.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O vídeo editado retornado pela API do LTX. A taxa e a contagem de quadros coincidem com a entrada e o áudio dela é mantido; se a largura ou a altura for ímpar, a API acrescenta um pixel para torná-la par. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoShotEdit/pt-BR.md)

---
**Source fingerprint (SHA-256):** `723d5114488a99fb27db37f52b3a702b76c582fd50dad69d92b1c8e3532f5275`
