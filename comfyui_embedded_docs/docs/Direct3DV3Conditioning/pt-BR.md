# Condicionamento Direct3D-V3

O nó Direct3D-V3 Conditioning codifica as imagens de referência e voxeliza a malha na estrutura esparsa do primeiro estágio do Direct3D-V3. Os estágios são 512, 1024 e 1536, cada um com seu próprio modelo; a cascata pode começar em qualquer um deles, e o nó Direct3D-V3 Upsample Stage configura os posteriores.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Faixa |
|-----------|-------------|-----------|----------|-------|
| `clip_vision` | Modelo de visão DINOv3 ViT-H/16+ usado para codificar as imagens. | CLIP_VISION | Sim | N/A |
| `resolução` | Grade SDF deste estágio; use o modelo da mesma resolução. As imagens também são codificadas para os estágios posteriores (padrão: `"512"`). | COMBO | Sim | `"512"`<br>`"1024"`<br>`"1536"` |
| `malha` | A malha grosseira na orientação da imagem frontal. | MESH | Sim | N/A |
| `front_image` | A imagem frontal, alinhada com a malha. Renders de argila ou imagens de mapa normal fornecem o máximo de detalhe de superfície; detalhes que são apenas pintados em uma foto colorida são em sua maioria perdidos. | IMAGE | Sim | N/A |
| `front_mask` | Máscara de primeiro plano, por exemplo, de Remove Background. Sem uma, a imagem inteira é o sujeito. | MASK | Não | N/A |
| `left_image` | O lado esquerdo do personagem, visto de frente, iluminado como a imagem frontal. Cada etapa também prevê a malha a partir de cada vista extra, integrada onde a superfície está voltada para aquela vista. | IMAGE | Não | N/A |
| `left_mask` | Máscara de primeiro plano da imagem esquerda. | MASK | Não | N/A |
| `back_image` | O lado de trás do personagem, visto de frente, iluminado como a imagem frontal. Cada etapa também prevê a malha a partir de cada vista extra, integrada onde a superfície está voltada para aquela vista. | IMAGE | Não | N/A |
| `back_mask` | Máscara de primeiro plano da imagem traseira. | MASK | Não | N/A |
| `right_image` | O lado direito do personagem, visto de frente, iluminado como a imagem frontal. Cada etapa também prevê a malha a partir de cada vista extra, integrada onde a superfície está voltada para aquela vista. | IMAGE | Não | N/A |
| `right_mask` | Máscara de primeiro plano da imagem direita. | MASK | Não | N/A |
| `top_image` | O topo do personagem, visto de cima para baixo com as costas na parte superior da imagem, iluminado como a imagem frontal. Cada etapa também prevê a malha a partir de cada vista extra, integrada onde a superfície está voltada para aquela vista. | IMAGE | Não | N/A |
| `top_mask` | Máscara de primeiro plano da imagem superior. | MASK | Não | N/A |
| `bottom_image` | A parte inferior do personagem, vista de baixo para cima com as costas na parte superior da imagem, iluminada como a imagem frontal. Cada etapa também prevê a malha a partir de cada vista extra, integrada onde a superfície está voltada para aquela vista. | IMAGE | Não | N/A |
| `bottom_mask` | Máscara de primeiro plano da imagem inferior. | MASK | Não | N/A |

**Observação:** As entradas de vista extra (esquerda, trás, direita, superior, inferior) são opcionais e marcadas como avançadas. As entradas de máscara são interpoladas para o tamanho da imagem quando diferem. Use o modelo cuja resolução corresponda ao estágio selecionado.

## Saídas

| Nome de Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `positivo` | Condicionamento positivo com as imagens codificadas e a estrutura esparsa voxelizada deste estágio. | CONDITIONING |
| `negativo` | Condicionamento negativo para este estágio. | CONDITIONING |
| `LATENT` | O latente produzido para este estágio, para alimentar um sampler; o latente amostrado vai para o nó Upsample Stage. | LATENT |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Conditioning/pt-BR.md)

---
**Source fingerprint (SHA-256):** `e3bf8f397b3581fbe08ce02e695516605fded4bf5d5698ff2362e0cff51b43ce`
