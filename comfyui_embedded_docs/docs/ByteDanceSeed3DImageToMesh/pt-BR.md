# ByteDance Seed3D 3.0: Image(s) to Mesh

Transforme fotos de um objeto em uma malha 3D sem textura com o ByteDance Seed3D 3.0, para impressão 3D ou como modelo base. A vista frontal é obrigatória; uma vista traseira corrige o lado que a vista frontal não consegue mostrar.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image_front` | Vista frontal do objeto. Obrigatória. | IMAGE | Sim | — |
| `image_back` | Vista traseira opcional do objeto. Uma vista traseira corrige o lado que a vista frontal não consegue mostrar. | IMAGE | Não | — |
| `image_left` | Vista esquerda opcional do objeto. | IMAGE | Não | — |
| `image_right` | Vista direita opcional do objeto. | IMAGE | Não | — |
| `image_top` | Vista superior opcional do objeto. | IMAGE | Não | — |
| `image_bottom` | Vista inferior opcional do objeto. | IMAGE | Não | — |
| `geometry_quality` | Nível de detalhe da malha. Relevo fino de superfície começa em `high`; modelos `low` e `medium` têm cerca de 2 unidades de diâmetro, `high` e acima cerca de 1. Selecionar um nível revela `face_count`, e `geometry_detail` para `high` e acima. (padrão: `"low"`) | DYNAMIC_COMBO | Sim | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `file_format` | Formato da malha de saída. `glb` retorna uma malha GLB; `stl` e `3mf` retornam um arquivo pronto para impressão dimensionado para `size_mm`. (padrão: `"glb"`) | DYNAMIC_COMBO | Sim | `"glb"`<br>`"stl"`<br>`"3mf"` |
| `seed` | A seed determina se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de qualidade de geometria

Essas entradas aparecem abaixo de `geometry_quality`; `geometry_detail` é exibido apenas para `high`, `xhigh` e `ultra`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `face_count` | Número de faces a gerar. Os limites dependem de `geometry_quality`: low 10,000 a 500,000 (padrão 300,000), medium 30,000 a 1,000,000 (padrão 500,000), high 30,000 a 2,000,000 (padrão 1,500,000), xhigh 1,500,000 a 2,500,000 (padrão 2,000,000), ultra 2,000,000 a 3,500,000 (padrão 2,500,000). Passo 1000. | INT | Sim | Depende de `geometry_quality` |
| `geometry_detail` | `micro` mantém detalhes finos de superfície; `smooth` favorece superfícies mais suaves. (padrão: `"micro"`) | COMBO | Sim | `"micro"`<br>`"smooth"` |

### Entradas de formato de arquivo

Essas entradas aparecem quando `file_format` está definido como `stl` ou `3mf`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `size_mm` | Comprimento do lado mais longo do modelo em milímetros. (padrão: 100) | INT | Sim | 1 a 1000 |

**Nota:** Cada imagem é preenchida com branco até uma proporção de aspecto de no máximo 2.5:1 e ampliada quando seu lado menor tem menos de 300 pixels antes do upload. Um lote de imagens conta como sua primeira imagem.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `model_3d` | A malha 3D gerada no formato de arquivo selecionado. | FILE3DANY |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToMesh/pt-BR.md)

---
**Source fingerprint (SHA-256):** `a712e922acbb26b117e690864d947995ad7a4e9750194223d77591a1917fb4c1`
