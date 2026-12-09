# Agendador Ideogram 4

O nó Ideogram 4 Scheduler gera uma sequência de valores sigma (níveis de ruído) para o processo de amostragem por difusão, com base no agendamento de referência do Ideogram 4. Ele cria um agendamento de ruído personalizado que se adapta às dimensões da imagem e permite ajustes finos por meio de parâmetros estatísticos.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `passos` | O número de etapas de amostragem para as quais gerar o agendamento (padrão: 20). A saída contém `steps + 1` valores sigma. Use 12 para o Ideogram 4.6. | INT | Sim | 1 a 200 |
| `largura` | A largura da imagem em pixels (padrão: 1024). A resolução em relação a uma referência de 512×512 desloca o agendamento de ruído. | INT | Sim | 256 a 8192 (passo: 16) |
| `altura` | A altura da imagem em pixels (padrão: 1024). A resolução em relação a uma referência de 512×512 desloca o agendamento de ruído. | INT | Sim | 256 a 8192 (passo: 16) |
| `mu` | O parâmetro de média para a distribuição logit-normal, controlando o nível central de ruído (padrão: 0.0). Use 1.25 para o Ideogram 4.6. | FLOAT | Sim | -10.0 a 10.0 (passo: 0.05) |
| `std` | O parâmetro de desvio padrão para a distribuição logit-normal, controlando a dispersão dos níveis de ruído (padrão: 1.75). Use 2.25 para o Ideogram 4.6. | FLOAT | Sim | 0.1 a 5.0 (passo: 0.05) |
| `alpha` | Deslocamento de resolução da média do agendamento, aplicado como `mu + alpha * log((width × height) / (512 × 512))` (padrão: 0.5). Use 0.25 para o Ideogram 4.6. | FLOAT | Não | 0.0 a 2.0 (passo: 0.05) |

Nota: O agendamento é derivado de uma distribuição logit-normal sobre o tempo de referência. O termo de resolução igual a `alpha * log((width × height) / (512 × 512))` é adicionado a `mu`, fazendo com que imagens maiores ou menores desloquem o agendamento em relação a uma referência de 512×512 no mesmo valor de `mu`. O Ideogram 4 é o agendamento de referência; para o Ideogram 4.6, use `steps` 12, `mu` 1.25, `std` 2.25 e `alpha` 0.25.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `SIGMAS` | Um tensor de valores sigma que representa o agendamento de ruído, com comprimento igual a `steps + 1`. Os valores decrescem de ruído alto para ruído baixo, com o valor final definido como 0.0 para remoção completa de ruído. | SIGMAS |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram4Scheduler/pt-BR.md)

---
**Source fingerprint (SHA-256):** `6a1a770ca8c23c5ac2e01c88a64d677a7fe127e57a24de9edf4853318efa8c51`
