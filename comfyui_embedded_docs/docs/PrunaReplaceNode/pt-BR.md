# Pruna P-Video-2 Pro Replace

Substitua uma ou duas pessoas em um vídeo pelas pessoas de suas fotos usando o Pruna P-Video-2 Pro Replace. O movimento, a câmera e o som do vídeo são mantidos, e a saída é renderizada a 24 fps.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `video` | Vídeo de origem, com 1 a 120 segundos de duração e proporção de aspecto de 1:4 a 4:1. | VIDEO | Sim | 1 a 120 segundos; proporção de aspecto 1:4 a 4:1 |
| `images` | Uma foto por nova pessoa. Duas fotos são para duas pessoas: sem um prompt, elas substituem as pessoas da esquerda para a direita e, se o vídeo mostrar apenas uma pessoa, uma segunda é adicionada. | AUTOGROW | Sim | 1 a 2 imagens |
| `prompt` | Opcional: quem se torna quem. Se o vídeo tiver várias pessoas ou cortes, diga quem substituir em cada tomada, por exemplo "Em cada tomada, substitua apenas a mulher jovem pela mulher da imagem 1. Mantenha o homem idoso inalterado." (padrão: vazio) Até 5000 caracteres. | STRING | Sim | Até 5000 caracteres |
| `resolution` | Resolução de saída (padrão: `"768p"`). | COMBO | Sim | `"480p"`<br>`"768p"`<br>`"1080p"`<br>`"2k"`<br>`"4k"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed (padrão: 42). | INT | Sim | 0 a 2147483647<br>Passo: 1 |

**Notas:**

- Conecte pelo menos uma foto da nova pessoa; o nó gera um erro quando nenhuma foto está conectada.
- O vídeo de origem deve ter de 1 a 120 segundos de duração e proporção de aspecto de 1:4 a 4:1. O prompt aceita no máximo 5000 caracteres.
- Quando o vídeo de origem tem uma faixa de áudio, ela é mantida na saída.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `video` | O vídeo com as pessoas substituídas. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaReplaceNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `fdc507c234137b3894d21dc7eef80319604985011ad71d0f8abaddae513fab08`
