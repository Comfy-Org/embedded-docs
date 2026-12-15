# VEED Fabric 2.0

Transforma uma imagem estática e uma faixa de fala em um vídeo falado, com sincronia labial, usando o VEED Fabric 2.0. Feito para tomadas longas, de até 5 minutos; o vídeo tem a mesma duração do áudio.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | Imagem com um rosto claramente visível. O vídeo tem proporção 16:9, 9:16, 1:1 ou próxima de 3:2 ou 2:3; a imagem é cortada para a proporção mais próxima entre essas. | IMAGE | Sim | - |
| `audio` | Fala para sincronização labial, de 1 a 300 segundos. Define a duração do vídeo. | AUDIO | Sim | 1 a 300 segundos |
| `resolution` | Resolução de saída. Padrão: `"1080p"`. | COMBO | Sim | `"720p"`<br>`"1080p"`<br>`"2k"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* A faixa de fala deve ter entre 1 e 300 segundos; o vídeo tem a mesma duração do áudio.
* A imagem é cortada para a proporção suportada mais próxima: 16:9, 9:16, 1:1, 3:2 ou 2:3.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo falado: a imagem de entrada animada para corresponder à faixa de fala. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabric2Node/pt-BR.md)

---
**Source fingerprint (SHA-256):** `47a63f668e3a532db689874bd6e6b60c8ce62043cafdc5c77dff67d83faf509c`
