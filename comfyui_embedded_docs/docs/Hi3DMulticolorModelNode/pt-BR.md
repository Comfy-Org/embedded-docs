# Hi3D: Modelo multicolorido

Reduza um modelo texturizado a algumas cores planas para impressão 3D multimaterial com o Hi3D. Cada região de cor retorna como sua própria malha, para que um fatiador possa atribuir um filamento a ela.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Um modelo GLB texturizado. | FILE3D | Sim | GLB |
| `colors` | Número de cores planas a manter; 0 usa quantas cores o modelo precisar (padrão: 4). | INT | Sim | 0 a 8 |
| `format` | Formato do arquivo de saída. 3MF abre em fatiadores; não tem pré-visualização (padrão: `"GLB"`). | COMBO | Sim | `"GLB"`<br>`"3MF"` |
| `seed` | Semente que controla se o nó é executado novamente; os resultados não são determinísticos independentemente da semente (padrão: 42). | INT | Sim | 0 a 2147483647 |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `model_3d` | O modelo recolorido no formato selecionado. | FILE3D |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMulticolorModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `6726661a97b5b66d0c8323c0977fb8ca69fc1493e6ea0cfd6405f5c673099988`
