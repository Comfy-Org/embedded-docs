# Hi3D: Modelo com Textura

Pinte um modelo GLB existente a partir de uma imagem de referência com o Hi3D. A geometria é mantida, apenas a superfície muda, portanto ele recobre um modelo escaneado ou um modelo de argila sem remalhamento.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Qualquer modelo GLB, com ou sem textura. A geometria é mantida. | FILE3D | Sim | GLB |
| `imagem` | Imagem de referência que fornece as novas cores. | IMAGE | Sim | Imagem única |
| `modelo` | Nível de textura. `"Flash"` gera uma textura de 4096 px, `"Quality"` 8192 px (padrão: `"Quality"`). | COMBO | Sim | `"Flash"`<br>`"Quality"` |
| `pbr` | Adiciona um mapa de metalicidade-rugosidade (padrão: True). | BOOLEAN | Sim | True / False |
| `semente` | Semente que controla se o nó será reexecutado; os resultados são não determinísticos independentemente da semente (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Nota:** A entrada deve ser um arquivo GLB. O nó verifica o formato antes do envio e rejeita qualquer outro formato.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `GLB` | O modelo repintado em formato GLB. | FILE3DGLB |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `50dad7242d6389d6dc99b4fbbb1ec3d750efb3d6d71a279ebe3ea9f7e3fa0cc3`
