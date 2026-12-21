# Ladrilhamento sem emendas

Faz o modelo gerar imagens que se emendam perfeitamente ao envolver a atenção ao redor das bordas da imagem. Combine-o com Seamless Tiling (VAE) para que a decodificação também envolva as bordas.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo` | Modelo a receber patch. | MODEL | Sim | - |
| `tile_x` | Envolve a atenção pelas bordas esquerda e direita (padrão: True). | BOOLEAN | Sim | True / False |
| `tile_y` | Envolve a atenção pelas bordas superior e inferior (padrão: True). | BOOLEAN | Sim | True / False |

**Nota:** Os modelos suportados são Flux.1, Flux.3, Krea 2, Qwen Image e Qwen Image Edit, Qwen Image 2.1, Z-Image, Ideogram 4 e 4.6, MOSS-Image, MiniMax H3 (cada quadro de vídeo é envolvido) e MiniMax H3 Image. Com ambos `tile_x` e `tile_y` desativados, o patch não faz nada.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `model` | O modelo com patch aplicado e envolvimento das bordas ativado. | MODEL |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTiling/pt-BR.md)

---
**Source fingerprint (SHA-256):** `95def701c14f4575da917f0e869bea1a679e05af08720f44d171d7bc86de336b`
