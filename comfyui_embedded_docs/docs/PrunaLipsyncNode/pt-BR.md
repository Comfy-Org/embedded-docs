# Pruna P-Video-2 Pro Lipsync

Sincronize os lábios de uma pessoa em um vídeo com uma nova fala usando Pruna P-Video-2 Pro Lipsync. A fala se torna a trilha sonora, e a saída é renderizada a 24 fps.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `video` | Vídeo com um rosto visível, com pelo menos 1 segundo de duração e até 200 MB como H.264 MP4. Com vários rostos, apenas um é sincronizado. A saída tem no máximo 1080p. | VIDEO | Sim | Pelo menos 1 segundo; até 200 MB como H.264 MP4 |
| `audio` | Nova fala, com pelo menos 1 segundo de duração. A saída tem a duração do menor entre o vídeo e o áudio; pelo menos um deles deve ter 60 segundos ou menos. | AUDIO | Sim | Pelo menos 1 segundo |
| `seed` | Seed para a geração (padrão: 42). A mesma seed repete o resultado. | INT | Sim | 0 a 2147483647<br>Passo: 1 |

**Notas:**

- O vídeo precisa ter um rosto visível e deve ter pelo menos 1 segundo de duração; o áudio deve ter pelo menos 1 segundo de duração.
- A saída tem a duração do menor entre o vídeo e o áudio, portanto, pelo menos um deles deve ter 60 segundos ou menos, caso contrário, o nó gera um erro.
- O vídeo pode ter no máximo 200 MB como H.264 MP4, e a saída tem no máximo 1080p.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `video` | O vídeo com a nova fala sincronizada nos lábios. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaLipsyncNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `1869a471b1e7bff76e47850f73831b6e14c1f08c4ddcac5665d834d381040734`
