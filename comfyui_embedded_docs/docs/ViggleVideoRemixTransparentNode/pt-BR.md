# Viggle Video Remix (Transparente)

O nó Viggle Video Remix (Transparent) substitui a pessoa principal de um vídeo por um personagem de uma imagem usando o Viggle e retorna os quadros e uma máscara do personagem. Use Join Image with Alpha e Save WEBM para gravar um vídeo transparente: escolha o codec vp9 (o av1 descarta o canal alfa) e ajuste fps para 25 (o padrão é 24). O custo é proporcional à duração da saída.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagem` | O personagem que substitui a pessoa principal no vídeo. Uma imagem. | IMAGE | Sim | N/A |
| `vídeo` | A fonte de movimento. Apenas a pessoa principal (frontal, central) é substituída; as demais permanecem. 0.5 a 60 s, até 100 MB. | VIDEO | Sim | 0.5 a 60 segundos |
| `modelo` | O V4 mantém as proporções e os detalhes do personagem; o V3 afina o personagem em direção às proporções humanas (padrão: `"V4"`). | COMBO | Sim | `"V3"`<br>`"V4"` |
| `semente` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Nota:** A entrada de imagem deve conter exatamente uma imagem; um lote é recusado. O vídeo é convertido para MP4 (H.264) antes do upload, dimensões ímpares são cortadas para pares, e um vídeo acima de 100 MB é recusado.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `imagens` | Quadros a 25 fps. Ajuste fps do Save WEBM para 25; o padrão é 24. | IMAGE |
| `máscara` | 1 onde está o fundo. Use Join Image with Alpha e Save WEBM (somente codec vp9) para um vídeo transparente; adicione Invert Mask antes de Image Composite Masked. | MASK |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixTransparentNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `cb2985704f258f2f755abc152d230da166720a155ea2d8e85704b5da55190b05`
