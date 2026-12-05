# LTX Video Compositing

LTX Video Compositing é um nó de API que combina um elemento colado sobre a filmagem à cena. Você conecta a composição preliminar, em que o elemento já está posicionado sobre a imagem base, e o LTX ajusta a luz e a cor do elemento à cena, suaviza as bordas e adiciona sombras de contato e reflexos. A saída mantém a taxa de quadros, a contagem de quadros e o áudio do vídeo de entrada, e o tamanho acompanha a entrada, exceto que uma largura ou altura ímpar é completada com um pixel.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `video` | A composição preliminar: o elemento já posicionado sobre a filmagem. Deve rodar a 20 a 60 quadros por segundo, durar no máximo 20 segundos e ter pelo menos 448x256 e no máximo 3840x2176 em qualquer orientação. | VIDEO | Sim | — |
| `prompt` | Descreva a cena finalizada: o elemento colado e onde ele está posicionado, de onde a luz vem e as sombras ou reflexos que você deseja. Mencionar outro objeto ou posição faz o LTX adicionar um. Deixe vazio para permitir que o LTX mantenha a composição próxima da entrada. (padrão: vazio) | STRING | Sim | Até 5000 caracteres |
| `seed` | A seed determina se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 4294967295 |

**Nota:** O limite de quadros depende da área em pixels do vídeo de entrada: até 921.600 pixels (1280x720) permite 1689 quadros, até 2.073.600 pixels (1920x1080) 761 quadros, até 3.686.400 pixels (2560x1440) 417 quadros e acima disso 185 quadros. Reajuste o tempo ou corte os clipes mais longos antes de conectá-los. O `prompt` pode ficar vazio; nesse caso o LTX se baseia apenas na composição.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `video` | O vídeo composto retornado pela API do LTX. A taxa e a contagem de quadros coincidem com a entrada e o áudio dela é mantido; se a largura ou a altura for ímpar, a API acrescenta um pixel para torná-la par. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/pt-BR.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
