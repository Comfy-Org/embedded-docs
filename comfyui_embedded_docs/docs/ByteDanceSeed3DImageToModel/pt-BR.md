# ByteDance Seed3D 3.0: Image(s) to Model

Transforme fotos de um objeto em um modelo 3D texturizado com o ByteDance Seed3D 3.0. A vista frontal é obrigatória; uma vista traseira corrige o lado que a vista frontal não consegue mostrar. O nó também retorna os mapas de cor base, metálico e rugosidade da textura gerada.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image_front` | Vista frontal do objeto. Obrigatória. | IMAGE | Sim | — |
| `image_back` | Vista traseira opcional do objeto. Uma vista traseira corrige o lado que a vista frontal não consegue mostrar. | IMAGE | Não | — |
| `image_left` | Vista lateral esquerda opcional do objeto. | IMAGE | Não | — |
| `image_right` | Vista lateral direita opcional do objeto. | IMAGE | Não | — |
| `image_top` | Vista superior opcional do objeto. | IMAGE | Não | — |
| `image_bottom` | Vista inferior opcional do objeto. | IMAGE | Não | — |
| `geometry_quality` | Nível de detalhe da malha. O relevo fino da superfície começa em `high`; os modelos `low` e `medium` têm cerca de 2 unidades de diâmetro, e `high` e acima cerca de 1. Selecionar um nível revela `face_count`, e `geometry_detail` para `high` e acima. (padrão: `"low"`) | DYNAMIC_COMBO | Sim | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `texture_resolution` | Resolução dos mapas de textura gerados. (padrão: `"4k"`) | COMBO | Sim | `"4k"`<br>`"8k"` |
| `file_format` | Formato do arquivo do modelo 3D. (padrão: `"glb"`) | COMBO | Sim | `"glb"`<br>`"usdz"` |
| `seed` | A semente determina se o nó deve ser executado novamente; os resultados não são determinísticos, independentemente da semente. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de qualidade de geometria

Essas entradas aparecem abaixo de `geometry_quality`; `geometry_detail` só é exibido para `high`, `xhigh` e `ultra`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `face_count` | Número de faces a gerar. Os limites dependem de `geometry_quality`: low 10.000 a 500.000 (padrão 300.000), medium 30.000 a 1.000.000 (padrão 500.000), high 30.000 a 2.000.000 (padrão 1.500.000), xhigh 1.500.000 a 2.500.000 (padrão 2.000.000), ultra 2.000.000 a 3.500.000 (padrão 2.500.000). Passo 1000. | INT | Sim | Depende de `geometry_quality` |
| `geometry_detail` | `micro` mantém o detalhe fino da superfície; `smooth` favorece superfícies mais lisas. (padrão: `"micro"`) | COMBO | Sim | `"micro"`<br>`"smooth"` |

**Observação:** Cada imagem é preenchida com branco até uma proporção de no máximo 2,5:1 e ampliada quando seu lado menor tem menos de 300 pixels antes do envio. Um lote de imagens conta apenas com sua primeira imagem.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `model_3d` | O modelo 3D texturizado gerado no formato de arquivo selecionado. | FILE3DANY |
| `base_color` | O mapa de cor base da textura gerada. | IMAGE |
| `metallic` | O mapa de metalicidade, obtido da textura de metalicidade-rugosidade. | IMAGE |
| `roughness` | O mapa de rugosidade, obtido da textura de metalicidade-rugosidade. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToModel/pt-BR.md)

---
**Source fingerprint (SHA-256):** `6df8810b9a8e84b3a9c9b596bbdebb3ec027add1d2db5b45d7add2b556513077`
