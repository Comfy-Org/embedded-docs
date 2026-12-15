# HappyWan Image to Video

Este nó gera um vídeo a partir de um primeiro quadro, de um último quadro, ou de ambos, usando o modelo HappyWan. Conecte pelo menos um dos dois quadros e descreva o movimento desejado; o nó envia a solicitação para a API Wan e retorna o clipe finalizado junto com seu quadro final, para que você possa encadear tomadas adicionais a partir de onde o vídeo terminou.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `model` | A variante do modelo HappyWan a ser usada. `happywan-prime` é a variante de maior fidelidade e tem preço mais alto. | DYNAMIC_COMBO | Sim | `"happywan"`<br>`"happywan-prime"` |

### Entradas do happywan e do happywan-prime

Ambas as variantes do modelo expõem o mesmo conjunto de parâmetros.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `first_frame` | O quadro em que o vídeo começa. Conecte `first_frame`, `last_frame`, ou ambos; o nó falha quando nenhum é conectado. | IMAGE | Não | Imagem única, pelo menos 240×240 px, proporção de até 8:1 |
| `last_frame` | O quadro em que o vídeo termina. Conecte `first_frame`, `last_frame`, ou ambos. | IMAGE | Não | Imagem única, pelo menos 240×240 px, proporção de até 8:1 |
| `prompt` | Descreve o movimento e a cena. Pode ser deixado vazio. | STRING | Sim | Até 25000 caracteres |
| `resolution` | Resolução de saída. (padrão: `"720P"`) | COMBO | Sim | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `ratio` | Proporção de saída. Com `"adaptive"`, a saída mantém o formato do primeiro quadro, ou do último quadro quando ele for o único conectado; os demais valores recortam o quadro. | COMBO | Sim | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Duração de saída em segundos. Com `"auto"`, o modelo escolhe a duração, até 45 segundos. (padrão: `"5"`) | COMBO | Sim | `"auto"`<br>`"2"` até `"45"` (segundos inteiros) |
| `audio` | Se o vídeo de saída deve conter uma faixa de áudio. (padrão: true) | BOOLEAN | Sim | true<br>false |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |
| `watermark` | Se deve adicionar uma marca d'água gerada por IA ao resultado. Opção avançada. (padrão: false) | BOOLEAN | Sim | true<br>false |

**Restrições:**

- Pelo menos um entre `first_frame` e `last_frame` deve estar conectado; caso contrário, o nó gera um erro.
- Cada quadro conectado deve ser uma imagem única, não um lote, deve ter pelo menos 240×240 pixels e não pode ser mais extremo que 8:1 em nenhuma das direções.
- Com `ratio` definido como `"adaptive"`, a saída assume o formato do quadro conectado. Qualquer outro valor recorta o quadro para essa proporção.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
| --- | --- | --- |
| `video` | O vídeo gerado. Inclui uma faixa de áudio quando `audio` está habilitado. | VIDEO |
| `last_frame` | O quadro final do vídeo gerado, utilizável como o primeiro quadro de uma tomada seguinte. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `928c14867756775354005e942ef7a21d1cec54b1d9d93faf068dc614eaedd354`
