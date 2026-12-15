# PixVerse V7 Text to Video

Gera um vídeo de até 60 segundos a partir de um prompt de texto com o PixVerse V7, opcionalmente com áudio nativo. Envie o prompt junto com a proporção de aspecto, qualidade, duração e configurações de áudio escolhidas; o nó aguarda o PixVerse terminar e retorna o vídeo finalizado.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | Configurações do modelo e de geração. | DYNAMIC_COMBO | Sim | `"PixVerse V7"` |

### Entradas do PixVerse V7

Estas entradas aparecem quando `model` está definido como `"PixVerse V7"`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt para a geração do vídeo. Marcadores de tempo como [0s-3s] posicionam ações e cortes na linha do tempo. Padrão: string vazia. | STRING | Sim | 1 a 20000 caracteres |
| `aspect_ratio` | Proporção de aspecto da saída. | COMBO | Sim | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"` |
| `quality` | Resolução da saída. O tamanho exato do quadro depende da proporção de aspecto; por exemplo, 480p é 854x480 em 16:9 e 640x640 em 1:1. Padrão: `"720p"`. | COMBO | Sim | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Duração do vídeo gerado em segundos. Padrão: 5. | INT | Sim | 3 a 60 |
| `generate_audio` | Gera uma faixa de áudio nativa junto com o vídeo. Padrão: True. | BOOLEAN | Sim | True<br>False |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* O `prompt` não pode ficar vazio após remover os espaços em branco ao redor e é limitado a 20000 caracteres.
* O nó aguarda o PixVerse terminar a geração do vídeo e depois faz o download dele. A solicitação falha com um erro quando o PixVerse já está executando seu número máximo de gerações simultâneas, a conta do provedor está sem créditos ou a moderação de conteúdo rejeita o prompt.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo gerado. Inclui uma faixa de áudio nativa quando `generate_audio` está habilitado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7TextToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `a2296cae9911ac83f454e91bd3f157e13ea7dc605cf247b4ea8cf26242af2e88`
