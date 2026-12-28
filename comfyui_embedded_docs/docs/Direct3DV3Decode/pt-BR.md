# Decodificação Direct3D-V3

O nó Direct3D-V3 Decode extrai a superfície do SDF amostrado com Surface Nets, no referencial da malha de entrada. Ele converte o latente produzido por uma etapa de amostragem Direct3D-V3 novamente em uma malha.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `amostras` | Linhas latentes de SDF amostrado a decodificar. Cada linha é posicionada no referencial da malha de onde veio. | LATENT | Sim | N/A |

**Nota:** Quando o lote contém uma linha latente, a saída é uma única malha; várias linhas são empacotadas em um lote de malhas variável.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `malha` | A malha de superfície extraída. | MESH |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Decode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `223113801987132073fcccecf5e5f90bd005c205508cd20283a253313c895c49`
