# ResizeAndPadImage

O nó ResizeAndPadImage redimensiona uma imagem para caber dentro de dimensões especificadas, mantendo sua proporção original. Ele escala a imagem proporcionalmente para caber na largura e altura alvo e, em seguida, adiciona preenchimento ao redor das bordas para preencher qualquer espaço restante. A cor do preenchimento e o método de interpolação podem ser personalizados para controlar a aparência das áreas preenchidas e a qualidade do redimensionamento.

## Entradas

| Parâmetro | Descrição | Tipo de Dado | Obrigatório | Faixa |
| --- | --- | --- | --- | --- |
| `imagem` | A imagem de entrada a ser redimensionada e preenchida | IMAGE | Sim | - |
| `largura_alvo` | A largura desejada da imagem de saída (padrão: 512) | INT | Sim | 1 a MAX_RESOLUTION |
| `altura_alvo` | A altura desejada da imagem de saída (padrão: 512) | INT | Sim | 1 a MAX_RESOLUTION |
| `cor_do_preenchimento` | A cor a ser usada para as áreas de preenchimento ao redor da imagem redimensionada (padrão: "white") | COMBO | Sim | "white"<br>"black" |
| `interpolação` | O método de interpolação usado para redimensionar a imagem (padrão: "area") | COMBO | Sim | "area"<br>"bicubic"<br>"nearest-exact"<br>"bilinear"<br>"lanczos"<br>"ravu" |

## Saídas

| Nome da Saída | Descrição | Tipo de Dado |
| --- | --- | --- |
| `imagem` | A imagem de saída redimensionada e preenchida | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeAndPadImage/pt-BR.md)

---
**Source fingerprint (SHA-256):** `527a7260282f5233478e00fb33812c5a179d46f69db5e3c8546b8c2551dac176`
