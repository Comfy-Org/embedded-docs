# Topaz Hyperion Video HDR & Bit Depth

O nó Topaz Hyperion Video HDR & Bit Depth converte um vídeo SDR em HDR de 10 bits, ou um vídeo de 8 bits em 10 bits, com o Topaz Hyperion. A resolução e a taxa de quadros permanecem as mesmas.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
|-----------|-------------|-----------|----------|-------|
| `video` | O vídeo de entrada a ser convertido. Até 9000 quadros. | VIDEO | Sim | - |
| `model` | O modo de conversão do Hyperion. `"Hyperion 3 HDR"` converte vídeo SDR em HDR de 10 bits (PQ, BT.2020); `"Hyperion 3 Bit-Depth"` converte vídeo de 8 bits em 10 bits e o mantém em SDR. | DYNAMIC_COMBO | Sim | `"Hyperion 3 HDR"`<br>`"Hyperion 3 Bit-Depth"` |

### Entradas do Hyperion 3 Bit-Depth

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
|-----------|-------------|-----------|----------|-------|
| `banding_removal` | Intensidade da remoção de banding (padrão: 0.5). | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |
| `noise_removal` | Intensidade da remoção de ruído (padrão: 0.0). | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |
| `compression_removal` | Intensidade da remoção de artefatos de compressão (padrão: 0.5). | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |

**Restrições importantes:**

- `"Hyperion 3 HDR"` exige uma entrada SDR: um vídeo HDR ou HDR PQ gera um erro. Também requer pelo menos 10 quadros.
- O vídeo de entrada pode ter no máximo 9000 quadros.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `video` | O vídeo convertido. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoHyperion/pt-BR.md)

---
**Source fingerprint (SHA-256):** `463929747a4821c1f120181949abba798d03c9fdffeb2c3b5b310f9831a7dd29`
