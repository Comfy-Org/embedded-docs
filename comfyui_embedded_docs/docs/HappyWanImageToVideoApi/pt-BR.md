# HappyWan Imagem para Vídeo

Este nó gera um vídeo a partir de um primeiro quadro, um último quadro ou ambos usando o modelo HappyWan. Conecte pelo menos um dos dois quadros e descreva o movimento desejado; o nó envia a solicitação à API Wan e retorna o clipe finalizado junto com seu quadro final, para que você possa encadear tomadas adicionais a partir de onde o vídeo terminou.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `modelo` | A variante do modelo HappyWan a ser usada. `happywan-prime` é a variante de maior fidelidade e tem preço mais alto. | DYNAMIC_COMBO | Sim | `"happywan"`<br>`"happywan-prime"` |

### Entradas de happywan e happywan-prime

Ambas as variantes do modelo expõem o mesmo conjunto de parâmetros, exceto `resolution`: `happywan-prime` também oferece `"4K"` e `"4K HDR"`, e `"4K HDR"` renderiza uma saída HDR.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `first_frame` | O quadro a partir do qual o vídeo começa. Conecte `first_frame`, `last_frame` ou ambos; o nó falha quando nenhum dos dois está conectado. | IMAGE | Não | Imagem única, 240 a 8000 px por lado, proporção de até 8:1 |
| `last_frame` | O quadro em que o vídeo termina. Conecte `first_frame`, `last_frame` ou ambos. | IMAGE | Não | Imagem única, 240 a 8000 px por lado, proporção de até 8:1 |
| `prompt` | Descreve o movimento e a cena. Pode ser deixado vazio. | STRING | Sim | Até 25000 caracteres |
| `resolution` | Resolução de saída. (padrão: `"720P"`) | COMBO | Sim | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Proporção de saída. Com `"adaptive"`, a saída mantém a forma do primeiro quadro, ou do último quadro quando este é o único conectado; os outros valores cortam o quadro. | COMBO | Sim | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Duração de saída em segundos. Com `"auto"`, o modelo escolhe a duração, até 45 segundos. (padrão: `"5"`) | COMBO | Sim | `"auto"`<br>`"2"` a `"45"` (segundos inteiros) |
| `audio` | Se o vídeo de saída contém uma trilha de áudio. (padrão: true) | BOOLEAN | Sim | true<br>false |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |
| `watermark` | Se deve adicionar uma marca d'água gerada por IA ao resultado. Opção avançada. (padrão: false) | BOOLEAN | Sim | true<br>false |

**Restrições:**

- Pelo menos um entre `first_frame` e `last_frame` deve estar conectado, caso contrário o nó gera um erro.
- Cada quadro conectado deve ser uma única imagem, não um lote, deve ter 240 a 8000 pixels em cada lado e não deve ser mais extremo que 8:1 em nenhuma direção.
- Com `ratio` definido como `"adaptive"`, a saída assume a forma do quadro conectado. Qualquer outro valor corta o quadro para essa proporção.

## Saídas

| Nome de Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `video` | O vídeo gerado. Inclui uma trilha de áudio quando `audio` está ativado. | VIDEO |
| `último_quadro` | O quadro final do vídeo gerado, utilizável como primeiro quadro de uma tomada seguinte. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `23527e4ff2e46ecbc7bdb0d8bb25980d9b3806691bcf2c08998b0eec0e13b7bc`
