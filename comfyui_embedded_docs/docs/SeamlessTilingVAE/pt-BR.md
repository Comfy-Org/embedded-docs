# Ladrilhamento sem emendas (VAE)

Faz com que o VAE codifique e decodifique com as bordas da imagem envolvidas, de modo que imagens em mosaico não tenham emendas. Use-o junto com Seamless Tiling, que aplica o patch no modelo da mesma maneira.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `vae` | VAE ao qual aplicar o patch. | VAE | Sim | - |
| `tile_x` | Envolve as bordas esquerda e direita (padrão: True). | BOOLEAN | Sim | True / False |
| `tile_y` | Envolve as bordas superior e inferior (padrão: True). | BOOLEAN | Sim | True / False |

**Nota:** Defina ambas as opções como false quando a imagem não deve ser organizada em mosaico, para que suas bordas opostas não se misturem.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `vae` | O VAE com patch e o envolvimento de bordas ativado. | VAE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTilingVAE/pt-BR.md)

---
**Source fingerprint (SHA-256):** `bfbdf592d3f211b00dbbbef603765e74b158d8a6d4ddfea2137aeb86747fdf8c`
