# PixVerse V7 Reference to Video

Gera um vídeo de até 60 segundos a partir de imagens, vídeos e áudio de referência com o PixVerse V7. Nomeie as referências no prompt, por exemplo '@Image1 dança como @Video1 no ritmo de @Audio1'. Conecte pelo menos uma referência; o nó aguarda o PixVerse terminar e retorna o vídeo finalizado.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `model` | Configurações de modelo e geração. | DYNAMIC_COMBO | Sim | `"PixVerse V7"` |

### Entradas do PixVerse V7

Estas entradas aparecem quando `model` está definido como `"PixVerse V7"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `images` | Imagens de referência para personagens, produtos, cenas ou estilo, nomeadas @Image1, @Image2, ... no prompt. | AUTOGROW | Não | 0 a 30 imagens |
| `videos` | Vídeos de referência para movimento, movimentação de câmera ou conteúdo a editar, nomeados @Video1, @Video2, ... no prompt. Pelo menos 3 segundos cada e no máximo 30 segundos no total. Sua duração é cobrada adicionalmente ao resultado. | AUTOGROW | Não | 0 a 5 vídeos |
| `audios` | Áudio de referência para vozes, música ou ritmo, nomeado @Audio1, @Audio2, ... no prompt. Pelo menos 3 segundos cada e no máximo 30 segundos no total. | AUTOGROW | Não | 0 a 5 arquivos de áudio |
| `prompt` | Prompt descrevendo como usar as referências, que são nomeadas @Image1, @Video1, @Audio1. Opcional quando apenas áudio está conectado. Padrão: string vazia. | STRING | Sim | 0 a 20000 caracteres |
| `aspect_ratio` | Proporção de aspecto da saída. `auto` precisa de uma imagem ou vídeo de referência. | COMBO | Sim | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"`<br>`"auto"` |
| `quality` | Resolução da saída. O tamanho exato do quadro depende da proporção de aspecto, ex.: 480p é 854x480 em 16:9 e 640x640 em 1:1. Padrão: `"720p"`. | COMBO | Sim | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Duração do vídeo gerado em segundos. Padrão: 5. | INT | Sim | 3 a 60 |
| `generate_audio` | Gera uma faixa de áudio nativa junto com o vídeo. Padrão: True. | BOOLEAN | Sim | True<br>False |
| `seed` | A seed controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* Conecte pelo menos uma imagem, vídeo ou áudio de referência.
* `aspect_ratio` `"auto"` precisa de uma imagem ou vídeo de referência conectado; apenas com áudio, escolha uma proporção de aspecto fixa.
* O prompt é obrigatório, a menos que apenas áudio esteja conectado, e é limitado a 20000 caracteres.
* Cada vídeo de referência e cada clipe de áudio de referência deve ter pelo menos 3 segundos de duração, e os vídeos conectados podem totalizar no máximo 30 segundos (o mesmo limite se aplica aos clipes de áudio).
* Vídeos de referência são convertidos para MP4 (H.264); um vídeo maior que 50 MB gera um erro, e vídeos com lado maior superior a 3836 pixels são reduzidos.
* As referências são endereçadas como @Image1, @Video1, @Audio1 e assim por diante; nomear uma referência não conectada gera um erro.
* O nó aguarda o PixVerse terminar de gerar o vídeo e então o baixa. A requisição falha com um erro quando o PixVerse já está executando seu número máximo de gerações simultâneas, a conta do provedor está sem créditos ou a moderação de conteúdo rejeita o prompt.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `VIDEO` | O vídeo gerado. Inclui uma faixa de áudio nativa quando `generate_audio` está habilitado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ReferenceToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `a8475c8824059703f8abb4d1b957118b3d4464ced47f74f72254a8cc601e1f25`
