# Extensão de Vídeo HappyWan

Este nó continua um vídeo para a frente ou para trás usando o modelo HappyWan. Conecte o clipe e descreva o que acontece em seguida, ou o que aconteceu antes dele, e o nó retorna apenas a parte recém-gerada. Una o original à nova parte com o nó Concatenate Video para obter um clipe mais longo.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `modelo` | A variante do modelo HappyWan a usar. `happywan-prime` é a variante de maior fidelidade e tem preço mais alto. | DYNAMIC_COMBO | Sim | `"happywan"`<br>`"happywan-prime"` |

### Entradas do happywan e happywan-prime

Ambas as variantes do modelo expõem o mesmo conjunto de parâmetros, exceto `resolution`: `happywan-prime` também oferece `"4K"` e `"4K HDR"`, e `"4K HDR"` gera uma saída HDR.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `video` | O vídeo a estender. Escreva o prompt como uma continuação deste clipe. | VIDEO | Sim | 2 a 45 segundos, 24 a 60 fps, 240 a 4096 px por lado, no máximo 8:1, máx. 200 MB após codificação H.264 MP4 |
| `prompt` | Descreve o que acontece depois do vídeo. Para estender para trás, descreva o que acontece antes dele, por exemplo "Antes deste clipe, ...". Pode ficar vazio. | STRING | Sim | Até 25000 caracteres |
| `resolution` | Resolução de saída. (padrão: `"720P"`) | COMBO | Sim | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `duration` | Duração da nova parte em segundos. Com `"auto"`, o modelo escolhe a duração, até 45 segundos. (padrão: `"5"`) | COMBO | Sim | `"auto"`<br>`"2"` a `"45"` (segundos inteiros) |
| `audio` | Se o vídeo de saída contém uma faixa de áudio. (padrão: true) | BOOLEAN | Sim | true<br>false |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |
| `watermark` | Se deve adicionar uma marca d'água gerada por IA ao resultado. Opção avançada. (padrão: false) | BOOLEAN | Sim | true<br>false |

**Restrições:**

- O vídeo de entrada deve ter de 2 a 45 segundos, 24 a 60 fps, 240 a 4096 pixels em cada lado e no máximo 8:1 em qualquer direção. O nó o recodifica para H.264 MP4 antes do upload, e essa cópia codificada deve permanecer abaixo de 200 MB, portanto, um arquivo de origem com menos de 200 MB ainda pode ser rejeitado. Vídeos HDR (HDR ou HDR PQ) não são aceitos; conecte um vídeo SDR.
- A saída contém apenas a nova parte; o vídeo de origem não está incluído. Use Concatenate Video para unir os dois.
- A saída mantém a proporção do vídeo de entrada, e sua duração é a `duration` que você selecionar.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
| --- | --- | --- |
| `video` | A continuação recém-gerada. Não inclui o vídeo de entrada. | VIDEO |
| `último_quadro` | O quadro final da continuação, utilizável como primeiro quadro de uma tomada seguinte. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `0b718a4335db41e192ea022a1f248beb4c82e7eac56428ab9be6127aa138923b`
