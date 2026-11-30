# OpenAI GPT Image 2

Gera imagens de forma síncrona por meio do endpoint GPT Image da OpenAI. Ele pode criar novas imagens a partir de um prompt de texto ou editar imagens existentes quando uma imagem de entrada e uma máscara opcional são fornecidas. O nó oferece suporte ao modelo `gpt-image-2` e está marcado como obsoleto.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt de texto para GPT Image (padrão: "") | STRING | Sim | - |
| `seed` | Semente aleatória para geração; ainda não implementada no backend (padrão: 0) | INT | Não | 0 a 2147483647 |
| `qualidade` | Qualidade da imagem, afeta o custo e o tempo de geração (padrão: "low") | COMBO | Não | "low"<br>"medium"<br>"high" |
| `fundo` | Retorna a imagem com ou sem fundo (padrão: "auto") | COMBO | Não | "auto"<br>"opaque" |
| `tamanho` | Tamanho da imagem. Selecione "Custom" para usar a largura e a altura personalizadas (padrão: "auto") | COMBO | Não | "auto"<br>"1024x1024"<br>"1024x1536"<br>"1536x1024"<br>"2048x2048"<br>"2048x1152"<br>"1152x2048"<br>"3840x2160"<br>"2160x3840"<br>"Custom" |
| `n` | Quantas imagens gerar (padrão: 1) | INT | Não | 1 a 8 |
| `imagem` | Imagem de referência opcional para edição de imagem | IMAGE | Não | - |
| `mask` | Máscara opcional para inpainting (áreas brancas serão substituídas) | MASK | Não | - |
| `modelo` | Modelo GPT Image a usar (padrão: "gpt-image-2") | COMBO | Não | "gpt-image-2" |
| `custom_width` | Usado somente quando `size` é "Custom". Deve ser um múltiplo de 16 (padrão: 1024) | INT | Não | 1024 a 3840, passo 16 |
| `custom_height` | Usado somente quando `size` é "Custom". Deve ser um múltiplo de 16 (padrão: 1024) | INT | Não | 1024 a 3840, passo 16 |

**Restrições dos Parâmetros:**

- Quando `image` é fornecido, o nó usa o endpoint de edição de imagem.
- `mask` só pode ser usado quando `image` é fornecido.
- Ao usar `mask`, apenas imagens únicas são suportadas (o tamanho do lote deve ser 1).
- `mask` e `image` devem ter o mesmo tamanho.
- A largura e a altura personalizadas devem ser múltiplos de 16.
- A aresta mais longa de uma resolução personalizada deve ser 3840 ou menos.
- A proporção da resolução personalizada não deve exceder 3:1.
- O total de pixels da resolução personalizada deve estar entre 655.360 e 8.294.400.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `IMAGE` | Imagem(ns) gerada(s) ou editada(s). Várias imagens são retornadas como um lote; se as imagens retornadas tiverem dimensões diferentes, elas são redimensionadas para corresponder à primeira imagem. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/OpenAIGPTImage1/pt-BR.md)

---
**Source fingerprint (SHA-256):** `9acf7ef2536b4f21ab15c52046e106ac08412ce67c775ae2926cda8708fe4746`
