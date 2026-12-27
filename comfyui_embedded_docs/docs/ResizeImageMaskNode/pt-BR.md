# Redimensionar Imagem/Máscara

O nó Resize Image/Mask fornece vários métodos para alterar as dimensões de uma imagem ou máscara de entrada. Ele pode dimensionar por um multiplicador, definir dimensões específicas, corresponder ao tamanho de outra entrada ou ajustar com base na contagem de pixels, usando vários métodos de interpolação para qualidade.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `entrada` | A imagem ou máscara a ser redimensionada. | IMAGE ou MASK | Sim | Não aplicável |
| `tipo_de_redimensionamento` | O método usado para determinar o novo tamanho. Os parâmetros necessários mudam com base no tipo selecionado. | COMBO | Sim | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | O fator de escala. Obrigatório quando `tipo_de_redimensionamento` é `SCALE_BY` (padrão: 1.00). | FLOAT | Não | 0.01 a 8.0 |
| `width` | A largura desejada em pixels. Obrigatório quando `tipo_de_redimensionamento` é `SCALE_DIMENSIONS` ou `SCALE_WIDTH` (padrão: 512). | INT | Não | 0 a 16384 |
| `height` | A altura desejada em pixels. Obrigatório quando `tipo_de_redimensionamento` é `SCALE_DIMENSIONS` ou `SCALE_HEIGHT` (padrão: 512). | INT | Não | 0 a 16384 |
| `crop` | O método de recorte a ser aplicado quando as dimensões não correspondem à proporção. Disponível apenas quando `tipo_de_redimensionamento` é `SCALE_DIMENSIONS` ou `MATCH_SIZE` (padrão: "center"). | COMBO | Não | `"disabled"`<br>`"center"` |
| `longer_size` | O tamanho desejado para o lado maior da imagem. Obrigatório quando `tipo_de_redimensionamento` é `SCALE_LONGER_DIMENSION` (padrão: 512). | INT | Não | 0 a 16384 |
| `shorter_size` | O tamanho desejado para o lado menor da imagem. Obrigatório quando `tipo_de_redimensionamento` é `SCALE_SHORTER_DIMENSION` (padrão: 512). | INT | Não | 0 a 16384 |
| `megapixels` | O número total desejado de megapixels. Obrigatório quando `tipo_de_redimensionamento` é `SCALE_TOTAL_PIXELS` (padrão: 1.0). | FLOAT | Não | 0.01 a 16.0 |
| `match` | Uma imagem ou máscara cujas dimensões serão usadas para redimensionar a entrada para corresponder. Obrigatório quando `tipo_de_redimensionamento` é `MATCH_SIZE`. | IMAGE ou MASK | Não | Não aplicável |
| `multiple` | O número pelo qual a largura e a altura são tornadas divisíveis; útil para alinhamento de latentes (por exemplo, 8 ou 64). Obrigatório quando `tipo_de_redimensionamento` é `SCALE_TO_MULTIPLE` ou `STRETCH_TO_MULTIPLE` (padrão: 8). `SCALE_TO_MULTIPLE` redimensiona para o tamanho arredondado para baixo até o múltiplo mais próximo, que nunca é maior que a entrada, e faz recorte central para esse tamanho; retorna a entrada inalterada quando uma dimensão é menor que `multiple`. `STRETCH_TO_MULTIPLE` redimensiona cada dimensão para baixo até o múltiplo mais próximo sem recorte, mas nunca abaixo de `multiple`. Uma dimensão menor que `multiple` é elevada até `multiple`. | INT | Não | 1 a 16384 |
| `método_de_escala` | O algoritmo de interpolação usado para o redimensionamento (padrão: "area"). | COMBO | Sim | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"`<br>`"ravu"` |

**Observação:** O parâmetro `crop` só está disponível e é relevante quando `tipo_de_redimensionamento` está definido como `SCALE_DIMENSIONS` ou `MATCH_SIZE`. Ao usar `SCALE_WIDTH` ou `SCALE_HEIGHT`, a outra dimensão é redimensionada automaticamente para manter a proporção original.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `redimensionado` | A imagem ou máscara redimensionada, correspondendo ao tipo de dados da entrada. | IMAGE ou MASK |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `6155e5d5d98a2c7b14099bb42f4234f8da1a0fe714a10c16096546fbf6ad0a8c`
