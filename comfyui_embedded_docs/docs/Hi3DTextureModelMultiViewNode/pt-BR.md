# Hi3D: Texturizar modelo (várias vistas)

Pinte um modelo GLB existente a partir de uma vista frontal e, opcionalmente, vistas traseira, esquerda e direita com o Hi3D. A geometria é mantida; as vistas apenas orientam a textura.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Qualquer modelo GLB, texturizado ou não. A geometria é mantida. | FILE3D | Sim | GLB |
| `frente` | Vista frontal do modelo que fornece as novas cores. Obrigatória. | IMAGE | Sim | Imagem única |
| `traseira` | Vista traseira opcional do modelo. | IMAGE | Não | Imagem única |
| `esquerda` | Vista opcional do lado esquerdo do modelo. | IMAGE | Não | Imagem única |
| `direita` | Vista opcional do lado direito do modelo. | IMAGE | Não | Imagem única |
| `pbr` | Adiciona um mapa de metalicidade-rugosidade (padrão: True). | BOOLEAN | Sim | True / False |
| `semente` | Seed que controla se o nó é executado novamente; os resultados são não determinísticos independentemente da seed (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Nota:** A entrada deve ser um arquivo GLB. O nó verifica o formato antes do upload e rejeita qualquer outro. Somente `front` é obrigatório; conecte qualquer combinação de `back`, `left` e `right`.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `GLB` | O modelo repintado no formato GLB. | FILE3DGLB |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelMultiViewNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `6de4c671c100724b5c7a46483f559133adef1543045c37bff7d83f607ad8fb47`
