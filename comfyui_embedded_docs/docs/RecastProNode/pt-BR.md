# Recast Pro

Substitui uma ou duas pessoas ou animais em um vídeo pelos presentes nas suas fotos, mantendo o movimento, o movimento de câmera, os cortes e o som do vídeo. Conecte o clipe de origem e de 1 a 10 fotos de referência; um prompt opcional indica quem se torna quem.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `video` | Vídeo de origem, com 5 a 45 segundos de duração e pelo menos 256x256. | VIDEO | Sim | 5 a 45 segundos |
| `reference_images` | 1 a 10 fotos da nova pessoa ou animal, ou das duas novas pessoas/animais, com pelo menos 256x256 e proporção de aspecto de 0.4 a 2.5. Sem um prompt, todas as fotos devem mostrar a mesma pessoa ou animal. | AUTOGROW | Sim | 1 a 10 imagens |
| `prompt` | Opcional: quem se torna quem. Refira-se às fotos como @Image1, @Image2, ..., por exemplo: 'Substitua o homem à esquerda por @Image1 e a mulher por @Image2.' Nomeie todas as fotos ou nenhuma delas. No máximo duas pessoas ou animais. Padrão: string vazia. | STRING | Sim | 0 a 20000 caracteres |
| `keep_original_outfit` | Ativado: as novas pessoas sempre mantêm as roupas das pessoas que substituem. Desativado: elas também as mantêm, a menos que o prompt solicite o traje das fotos. Padrão: False. | BOOLEAN | Sim | True<br>False |
| `resolution` | Resolução de saída. Padrão: `"720p"`. | COMBO | Sim | `"480p"`<br>`"720p"`<br>`"1080p"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* O vídeo de origem deve ter de 5 a 45 segundos de duração e pelo menos 256x256 pixels.
* Cada foto de referência deve ter pelo menos 256x256 pixels e uma proporção de aspecto entre 0.4 e 2.5.
* Quando o prompt nomeia qualquer foto, todas as fotos conectadas devem ser nomeadas, e um nome que exceda a quantidade de fotos conectadas gera um erro. As únicas opções válidas são nomear todas as fotos ou não nomear nenhuma.
* O prompt é limitado a 20000 caracteres.
* A saída abrange no máximo duas pessoas ou animais; o movimento, o movimento de câmera, os cortes e o áudio do clipe de origem são preservados.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O vídeo resultante: o clipe de origem com as pessoas ou animais substituídos pelas suas fotos de referência. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RecastProNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3146b6b577ef6874d0f7bea76e4e854e8d72bea821313a800832e0cab803aff5`
