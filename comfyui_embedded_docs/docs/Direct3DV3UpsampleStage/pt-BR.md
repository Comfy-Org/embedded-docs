# Estágio de aumento de resolução Direct3D-V3

O nó Direct3D-V3 Upsample Stage configura o próximo estágio da cascata a partir do latente amostrado do estágio anterior: ele decodifica o latente e voxeliza a malha na resolução mais alta, reutilizando as características de imagem do primeiro estágio.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `positivo` | O condicionamento positivo do estágio anterior. | CONDITIONING | Sim | N/A |
| `amostras` | O latente amostrado do estágio anterior. | LATENT | Sim | N/A |
| `resolução` | Grade SDF deste estágio; use o modelo da mesma resolução (padrão: `"1024"`). | COMBO | Sim | `"1024"`<br>`"1536"` |

**Nota:** A entrada positive deve vir de um nó Direct3D-V3 Conditioning ou de um estágio Upsample anterior, caso contrário o nó gera um erro.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|---------------|-----------|---------------|
| `positivo` | Condicionamento positivo para este estágio. | CONDITIONING |
| `negativo` | Condicionamento negativo para este estágio. | CONDITIONING |
| `LATENT` | O latente produzido para este estágio, para alimentar um amostrador; o latente amostrado vai para o próximo estágio Upsample. | LATENT |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3UpsampleStage/pt-BR.md)

---
**Source fingerprint (SHA-256):** `2cde6240d7960bac894d1783dffb9397108798f4e68ab4f79cd3fce62808dff7`
