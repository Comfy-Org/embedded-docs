# VEED Fabric H3

Transforme uma imagem estática e uma faixa de fala em um vídeo falante com sincronia labial usando o VEED Fabric H3. O prompt pode direcionar gestos, objetos, emoção e movimento de câmera; o vídeo mantém a proporção da imagem e tem a mesma duração do áudio.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | Imagem com um rosto claramente visível. O vídeo mantém sua proporção. | IMAGE | Sim | - |
| `audio` | Fala para sincronizar labialmente, de 1 a 14 segundos. Define a duração do vídeo. | AUDIO | Sim | 1 a 14 segundos |
| `prompt` | Opcional. Descreva o que você quer ver: gestos, objetos, emoção e um movimento de câmera, por exemplo `Levanta a caneca, dá um gole e continua falando. Câmera estática.` Não escreva as palavras faladas. (padrão: `""`) | STRING | Sim | - |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |
| `resolution` | Lado curto do vídeo. O modelo renderiza em 768p; 1080p e 2k são ampliados a partir disso. (padrão: `"768p"`) | COMBO | Sim | `"768p"`<br>`"1080p"`<br>`"2k"` |

**Restrições:**

* A imagem deve ter pelo menos 128 pixels no lado curto, com uma proporção entre 1:4 e 4:1.
* A faixa de fala deve ter entre 1 e 14 segundos; ela define a duração do vídeo.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo falante: a imagem de entrada animada para corresponder à faixa de fala. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabricH3Node/pt-BR.md)

---
**Source fingerprint (SHA-256):** `529b07cda009100b29bbc5bb3ee14fca2f8301eb51ddfc0f5f3fba5233eb0ec3`
