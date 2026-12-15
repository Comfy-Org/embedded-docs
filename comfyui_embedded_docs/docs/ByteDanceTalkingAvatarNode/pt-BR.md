# ByteDance Talking Avatar

Anime um retrato em um vídeo com sincronia labial da pessoa falando ou cantando o áudio que você conectar. O nó mantém o enquadramento do retrato e conduz a boca, a expressão e o movimento da cabeça a partir do áudio, então uma única foto é suficiente. Use o prompt para direcionar a atuação ou para dizer qual pessoa fala quando várias aparecem na imagem.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `model` | Modelo a usar. Selecionar um modelo revela suas entradas abaixo. | DYNAMIC_COMBO | Sim | `"OmniHuman 2.0"` |
| `image` | Retrato da pessoa ou personagem a ser animado. Pelo menos 300 px em cada lado, proporção entre 1:2.5 e 2.5:1. | IMAGE | Sim | - |
| `audio` | Fala ou canto que conduz o vídeo, de 4 a 300 segundos. O vídeo tem a mesma duração do áudio, arredondada para cima para segundos inteiros. | AUDIO | Sim | 4 a 300 segundos |
| `prompt` | Direção opcional para movimento, emoção e câmera. Com várias pessoas na imagem, diga quem fala, por exemplo, "Apenas a mulher à direita está falando." Um diálogo com duas vozes é dividido entre duas pessoas automaticamente. (padrão: string vazia) | STRING | Não | Qualquer texto |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `VIDEO` | O vídeo com sincronia labial gerado a partir do retrato e do áudio. | VIDEO |

**Observações:**

- A imagem deve ter pelo menos 300 x 300 pixels com proporção entre 1:2.5 e 2.5:1, e o áudio deve ter entre 4 e 300 segundos, caso contrário o nó para com um erro.
- A saída mantém a proporção do retrato; a duração do vídeo segue o áudio em vez de uma configuração de duração.
- O prompt é opcional. Sem ele, a atuação segue apenas o áudio, e um prompt que nomeia um falante ajuda quando o retrato mostra mais de uma pessoa.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceTalkingAvatarNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `dc73ad49b9f0dceb7f95d9f448ec338d3884435eea70f94498724737e7d30a4a`
