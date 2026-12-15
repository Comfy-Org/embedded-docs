# MAGI-2 Referência para Vídeo

Gera um vídeo a partir de um prompt de texto e de imagens, vídeos ou áudio de referência com o modelo MAGI-2. A mídia de referência mantém personagens, locais, movimentos de câmera ou vozes consistentes e é referenciada no prompt como @Image1, @Video1 e @Audio1. O nó faz upload das referências, envia a solicitação à API MAGI e retorna um vídeo em 1080p de 4 a 30 segundos com áudio nativo quando `generate_audio` está ativado. É necessário conectar pelo menos uma entrada de referência.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Descrição textual do vídeo. Refira-se às referências conectadas como @Image1, @Video1 e @Audio1, numeradas por tipo de acordo com a ordem de entrada; cada imagem de um lote conta. Deve conter pelo menos um caractere que não seja espaço em branco. Padrão: vazio. | STRING | Sim | Texto multilinha, até 15.000 caracteres |
| `reference_images` | Slot expansível: conecte até 10 imagens de referência. Cada slot comporta uma imagem, e cada imagem de um lote conta para o limite. | IMAGE | Não | 0 a 10 imagens |
| `reference_videos` | Slot expansível: conecte até 5 vídeos de referência. Clipes com mais de 30 s são cortados para os primeiros 30 s, e cada tipo é limitado a 30 s no total; cada vídeo deve ter pelo menos 2 s de duração. | VIDEO | Não | 0 a 5 vídeos |
| `reference_audios` | Slot expansível: conecte até 5 clipes de áudio de referência. Clipes com mais de 30 s são cortados para os primeiros 30 s, e cada tipo é limitado a 30 s no total; áudios com menos de 2 s são preenchidos com silêncio. | AUDIO | Não | 0 a 5 clipes de áudio |
| `duration` | Duração do vídeo de saída em segundos. Padrão: 5. | INT | Sim | 4 a 30 segundos (passo 1) |
| `aspect_ratio` | Proporção do vídeo de saída. Padrão: 16:9. | COMBO | Sim | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Resolução do vídeo de saída. | COMBO | Sim | "1080p" |
| `generate_audio` | Se o vídeo de saída contém uma faixa de áudio nativa. Padrão: true. | BOOLEAN | Sim | true<br>false |
| `seed` | Semente usada para a geração. Alterar a semente executa o nó novamente; os resultados do MAGI-2 variam mesmo com a mesma semente. Padrão: 42. | INT | Sim | 0 a 4294967295 |

## Saídas

| Nome de saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O arquivo de vídeo gerado. Inclui uma faixa de áudio quando `generate_audio` está habilitado. | VIDEO |

**Restrições:**

- Conecte pelo menos uma entrada de imagem, vídeo ou áudio de referência; o nó falha quando os três slots de referência estão vazios.
- O prompt é obrigatório; um prompt vazio ou composto apenas por espaços em branco é rejeitado.
- No máximo 10 imagens de referência no total, contando cada imagem de cada lote.
- Cada vídeo de referência deve ter pelo menos 2 s de duração. Clipes com mais de 30 s são cortados para os primeiros 30 s, e a duração total de cada tipo de referência é limitada a 30 s. Quando as referências são cortadas, são consideradas a partir do início do clipe.
- Áudio de referência com menos de 2 s é preenchido com silêncio. Vídeos de referência maiores que 200 MB são reduzidos antes do upload para um orçamento de 1920×1080 pixels (2.073.600 pixels), mantendo a proporção.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ReferenceToVideoApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `b9bb733691c459cca647b8ffdbe089481a2be5f4ff33610ad4327f61fea98d7f`
