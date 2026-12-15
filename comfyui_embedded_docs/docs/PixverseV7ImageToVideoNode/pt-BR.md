# PixVerse V7 Image to Video

Anima uma imagem em um vídeo de até 60 segundos com o PixVerse V7, opcionalmente com áudio nativo. A saída mantém a proporção da imagem de entrada. Escolha a qualidade, a duração e as configurações de áudio; o nó aguarda o PixVerse terminar e retorna o vídeo finalizado.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | Imagem a ser animada. Sua proporção é mantida na saída. | IMAGE | Sim | - |
| `model` | Modelo e configurações de geração. | DYNAMIC_COMBO | Sim | `"PixVerse V7"` |

### Entradas do PixVerse V7

Estas entradas aparecem quando `model` está definido como `"PixVerse V7"`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt opcional que descreve o movimento a ser adicionado à imagem. Padrão: string vazia. | STRING | Sim | 0 a 20000 caracteres |
| `quality` | Resolução de saída. O tamanho exato do quadro depende da proporção, por exemplo, 480p é 854x480 em 16:9 e 640x640 em 1:1. Padrão: `"720p"`. | COMBO | Sim | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Duração do vídeo gerado em segundos. Padrão: 5. | INT | Sim | 3 a 60 |
| `generate_audio` | Gera uma faixa de áudio nativa junto com o vídeo. Padrão: True. | BOOLEAN | Sim | True<br>False |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* A imagem de entrada deve ter uma proporção entre 1:4 e 4:1.
* O `prompt` é limitado a 20000 caracteres e pode ficar vazio.
* O nó aguarda o PixVerse terminar de gerar o vídeo e então o baixa. A solicitação falha com um erro quando o PixVerse já está executando seu número máximo de gerações simultâneas, quando a conta do provedor está sem créditos ou quando a moderação de conteúdo rejeita a solicitação.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo gerado. Inclui uma faixa de áudio nativa quando `generate_audio` está habilitado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ImageToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `52ee7152bf644af717a892a6264740ec4737b8ae06f31b8832b6f63cdb1a166f`
