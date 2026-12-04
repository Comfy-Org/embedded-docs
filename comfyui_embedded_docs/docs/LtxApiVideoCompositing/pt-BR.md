# LTX Video Compositing

LTX Video Compositing é um nó de API que combina um elemento colado sobre a filmagem à cena. Você conecta a composição preliminar, em que o elemento já está posicionado sobre a imagem base, e o LTX ajusta a luz e a cor do elemento à cena, suaviza as bordas e adiciona sombras de contato e reflexos. A saída mantém o tamanho, a taxa de quadros, a contagem de quadros e o áudio do vídeo de entrada.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `video` | A composição preliminar: o elemento já posicionado sobre a filmagem. Deve rodar a 20 a 60 quadros por segundo, durar no máximo 20 segundos e ter pelo menos 448x256 e no máximo 3840x2176 em qualquer orientação. | VIDEO | Sim | — |
| `prompt` | Descreva a cena finalizada: o elemento colado e onde ele está posicionado, de onde a luz vem e as sombras ou reflexos que você deseja. Mencionar outro objeto ou posição faz o LTX adicionar um. Deixe vazio para permitir que o LTX mantenha a composição próxima da entrada. (padrão: vazio) | STRING | Sim | Até 5000 caracteres |
| `seed` | A seed determina se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 4294967295 |

**Nota:** O limite de contagem de quadros depende da resolução do vídeo de entrada: até 1689 quadros em 1280x720 ou menor, 761 quadros em 1080p, 417 quadros em 1440p e 185 quadros em 4K. Reajuste o tempo ou corte clipes mais longos antes de conectá-los. O `prompt` pode ser deixado vazio; nesse caso, o LTX conta apenas com a composição.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `video` | O vídeo composto retornado pela API do LTX. Ele corresponde ao tamanho, à taxa de quadros e à contagem de quadros da entrada e mantém o áudio de entrada. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/pt-BR.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
