# LTX Video AlphaGen

Extrai um mate alfa em escala de cinza (branco é o primeiro plano) que corresponde ao vídeo de entrada quadro a quadro. Máscaras opcionais escolhem qual sujeito recortar. Envie o mate para Get Video Components e Image To Mask para transformá-lo em uma máscara. O áudio não é mantido.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Faixa |
| --- | --- | --- | --- | --- |
| `vídeo` | Vídeo para recortar. No máximo 3840x2160 em qualquer orientação, com o lado menor de pelo menos 480 pixels. Até 3072 quadros em 1080p, 2800 quadros em 1440p e 720 quadros em 4K. | VIDEO | Sim | - |
| `semente` | Controla se o nó é executado novamente; os resultados são não determinísticos independentemente da seed. Padrão: 42. | INT | Não | 0 a 4294967295 |
| `mask_count` | Quantas máscaras de sujeito enviar. Com 0, o LTX recorta o sujeito principal. Comece com uma máscara no quadro 0; mais máscaras distribuídas pelo clipe mantêm um sujeito rápido rastreado. Padrão: `"0"`. | DYNAMIC_COMBO | Não | `"0"`<br>`"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"` |

### Entradas de máscara

Essas entradas aparecem uma vez por máscara, nomeadas `mask_1` / `frame_1` até `mask_N` / `frame_N` para a quantidade selecionada.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Faixa |
| --- | --- | --- | --- | --- |
| `mask_N` | Uma máscara aproximada desenhada em um quadro de vídeo: branco sobre o sujeito a manter, preto sobre o restante. Use branco e preto puros; áreas cinzentas vazam para o mate. | MASK | Sim | - |
| `frame_N` | O quadro de vídeo em que esta máscara foi desenhada, contado a partir de 0, como na entrada `batch_index` de Get Image from Batch. (padrão: 0) | INT | Sim | 0 a 3071 |

**Nota:** Duas máscaras não podem usar o mesmo quadro, e cada quadro deve existir no vídeo. Uma máscara cuja proporção difere da proporção do vídeo em mais de cerca de 1% é redimensionada para o tamanho do vídeo antes de ser enviada.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `matte` | O mate alfa como vídeo, com um quadro para cada quadro de entrada e sem áudio. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoAlphaGen/pt-BR.md)

---
**Source fingerprint (SHA-256):** `7d1fadd036a6e68aa2555d9f9f69591836879172bbb12b59759b230fea4ba62e`
