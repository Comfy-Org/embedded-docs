# Empty ACE Music Flash Latent Audio

Cria um latente de áudio vazio para o modelo ACE Music v1 Flash, dimensionado para o número de segundos solicitado. Conecte o latente onde um latente é esperado e conecte a saída `seconds` de ACE Music Flash Generate Music à entrada `seconds` deste nó, para que o latente ainda corresponda à música quando ela terminar antes da duração máxima.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `seconds` | Comprimento do latente de áudio em segundos (padrão: 30). | FLOAT | Sim | 0.04 a 600 (passo 0.04) |
| `batch_size` | Número de amostras latentes no lote (padrão: 1). | INT | Sim | 1 a 4096 |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `LATENT` | O latente de áudio vazio, com 128 canais e um quadro por 1/25 de segundo de áudio. | LATENT |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/pt-BR.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
