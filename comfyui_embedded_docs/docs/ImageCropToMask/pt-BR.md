# Recortar imagem à máscara

Recorta uma imagem para a caixa delimitadora de sua máscara, produzindo um sujeito centralizado sobre uma cor de fundo sólida. O nó compõe a imagem mascarada sobre o fundo escolhido e redimensiona o resultado para as dimensões de saída especificadas, tornando-o adequado para pipelines 3D que esperam um sujeito centralizado, sem fundo, em uma resolução fixa.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Faixa |
|-----------|-------------|-----------|----------|-------|
| `imagens` | A imagem de entrada ou o lote de imagens a ser recortado. | IMAGE | Sim | — |
| `máscaras` | A máscara ou o lote de máscaras que define a área do sujeito. Uma única máscara é aplicada a todas as imagens; caso contrário, o tamanho do lote de máscaras deve corresponder ao tamanho do lote de imagens. Se a resolução da máscara for diferente da resolução da imagem, a máscara será redimensionada automaticamente para corresponder. | MASK | Sim | — |
| `largura` | Largura de saída em pixels. (padrão: 1024) | INT | Sim | 64 a 4096 (passo 8) |
| `altura` | Altura de saída em pixels. (padrão: 1024) | INT | Sim | 64 a 4096 (passo 8) |
| `pad_factor` | Margem extra ao redor da caixa delimitadora da máscara como multiplicador. (padrão: 1.0) | FLOAT | Sim | 1.0 a 2.0 (passo 0.01) |
| `grow_mask` | Aumenta ou reduz a máscara nessa quantidade de pixels antes do recorte. Valores positivos expandem a máscara, valores negativos a reduzem. (padrão: 0) | INT | Sim | -32 a 32 (passo 1) |
| `plano de fundo` | Cor de fundo atrás do sujeito mascarado. (padrão: #000000) | COLOR | Sim | — |

Nota: A região de recorte é centralizada na caixa delimitadora da máscara e sua proporção corresponde a `width` / `height`. O nó detecta e corrige automaticamente uma máscara invertida (pixels de primeiro plano ao longo da borda, fundo no centro). Se a máscara não contiver pixels de primeiro plano, o nó tentará a máscara invertida; se essa também estiver vazia, ele registrará um aviso e recortará a imagem inteira. Um erro será gerado quando o tamanho do lote de máscaras não corresponder ao tamanho do lote de imagens e não for uma única máscara.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `imagens` | As imagens compostas recortadas (sujeito mascarado sobre a cor de fundo escolhida), redimensionadas para `width` x `height`. O tamanho do lote corresponde ao lote de imagens de entrada. | IMAGE |
| `masks` | A máscara recortada do sujeito, redimensionada para `width` x `height` e alinhada às imagens de saída. O tamanho do lote corresponde ao lote de imagens de entrada. | MASK |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageCropToMask/pt-BR.md)

---
**Source fingerprint (SHA-256):** `8cc34a2cbea327f1e4037f8b5cb6473c36083307b732211da6e66e1dd28c3be9`
