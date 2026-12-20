# Atenção Esparsa em Blocos do Modelo

O nó **Block Sparse Attention** modifica um modelo para que suas camadas de atenção se concentrem apenas nas partes mais relevantes da entrada, em vez de em tudo de uma vez, o que reduz o trabalho computacional necessário para sequências longas. A economia cresce com o comprimento da sequência, já que sequências curtas geralmente são mais rápidas com atenção normal (densa).

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | O modelo a ser patchado. | MODEL | Sim | N/A |
| `selection` | Método usado para escolher blocos de chave para atenção completa em nível de token (exibido como `method`). <br>`spark-attn`: o Spark-Attn (arXiv:2611.24256) não requer treinamento; ele reagrupa os tokens de cada cabeça para que cada bloco contenha chaves semelhantes, mantém exatamente uma porcentagem fixa dos blocos de chave e resume o restante por linha de consulta.<br>`sol-attn`: o Sparsifying Online Attention usa um limiar adaptativo sem treinamento para cada cabeça de atenção e bloco de consulta.<br>`sla`: o Sparse-Linear Attention mantém uma porcentagem fixa dos blocos de chave com maior pontuação; use apenas com pesos de modelo treinados para esse padrão.<br>`vsa`: o Video Sparse Attention (FastVideo) usa divisão em blocos 3D de vídeo e um ramo de atenção grosseiro aprendido; requer pesos de modelo treinados com VSA, como FastH3. | DYNAMIC_COMBO | Sim | `"spark-attn"`<br>`"sol-attn"`<br>`"sla"`<br>`"vsa"` |
| `start_percent` | Ponto percentual em que a atenção esparsa começa. Antes desse ponto, a atenção permanece densa. Padrão: 0.0. | FLOAT | Não | mín.: 0.0, máx.: 1.0, passo: 0.01 |
| `end_percent` | Ponto percentual em que a atenção esparsa termina. Após esse ponto, a atenção volta a ser densa. Padrão: 1.0. | FLOAT | Não | mín.: 0.0, máx.: 1.0, passo: 0.01 |
| `dense_blocks` | Blocos do transformer que sempre são executados de forma densa, por exemplo, '0, 1, 47-49'. Padrão: "" (vazio). Entrada avançada. | STRING | Não | Padrão: "" |
| `min_tokens` | Sequências mais curtas que isto permanecem densas. Padrão: 12288. Entrada avançada. | INT | Não | mín.: 0, máx.: 1048576, passo: 512 |
| `extra_tokens` | Tokens extras com maior pontuação que cada bloco de consulta atende além de seus blocos selecionados. Mais próximo do denso para mais tempo de atenção; 256 recomendado, 0 desativa. Usado por sol-attn e sla; ignorado por spark-attn e vsa. Padrão: 256. Entrada avançada. | INT | Não | mín.: 0, máx.: 256, passo: 64 |
| `sink_conditioning` | Apenas MiniMax-H3. `exact_kv`: cada consulta atende exatamente as linhas empacotadas de texto/áudio/referência (cerca de 3% de custo). `exact_kv_and_rows`: adicionalmente executa as linhas de consulta do áudio-alvo de forma densa (mantém o áudio gerado intacto); com spark-attn, todas as linhas de condicionamento. `text_and_audio`: como `exact_kv_and_rows` apenas para texto e áudio, então imagens/vídeos de referência e quadros-guia tornam-se esparsos junto com o vídeo-alvo (mais rápido com referências grandes). `off` desativa este comportamento. Padrão: "exact_kv_and_rows". Entrada avançada. | COMBO | Não | `"exact_kv"`<br>`"exact_kv_and_rows"`<br>`"text_and_audio"`<br>`"off"` |
| `verbose` | Registra em log se cada formato de atenção usou atenção esparsa ou por que permaneceu densa. Padrão: False. Entrada avançada. | BOOLEAN | Não | Padrão: False |

### Entradas do spark-attn

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `keep_percent` | Porcentagem de blocos de chave que cada bloco de consulta mantém exatamente; todos os outros blocos chegam a cada linha de consulta como uma chave de resumo ponderada. Quanto maior, mais próximo do denso. Padrão: 20.0. | FLOAT | Não | mín.: 0.5, máx.: 95.0, passo: 0.5 |

### Entradas do sol-attn

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `tau` | Limiar em sigmas da distribuição de pontuação. Quanto maior, mais esparso: 1.0 mantém cerca de 16% dos blocos de chave exatos, 1.5 cerca de 7%, 2.0 cerca de 2.7%. Padrão: 1.3. | FLOAT | Não | mín.: 0.0, máx.: 4.0, passo: 0.05 |

### Entradas do sla

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `keep_percent` | Porcentagem de blocos de chave que cada bloco de consulta mantém exatamente (os sinks e a diagonal ficam por cima). A seleção é aquela contra a qual LoRAs no estilo SLA são destiladas; sem esse tipo de LoRA, quanto maior, mais próximo do denso. Padrão: 10.0. | FLOAT | Não | mín.: 0.5, máx.: 95.0, passo: 0.5 |

### Entradas do vsa

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `keep_percent` | Porcentagem de blocos de vídeo que cada bloco de consulta mantém; checkpoints treinados com VSA, como FastH3-VSA, usam 10. Usa as camadas `to_gate_compress` do modelo para o ramo grosseiro quando presentes. Padrão: 10.0. | FLOAT | Não | mín.: 0.5, máx.: 95.0, passo: 0.5 |

**Observação:** Apenas os parâmetros pertencentes ao método selecionado no momento são exibidos na interface.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `model` | O modelo com atenção esparsa em blocos aplicada. | MODEL |

## Restrições e limitações

- Sequências mais curtas que `min_tokens`, blocos listados em `dense_blocks`, etapas de amostragem fora da janela de `start_percent` a `end_percent` e execuções com Ladrilhamento sem emendas ativo recorrem ao backend de atenção densa do modelo selecionado pelo nó Model Attention Backend.
- `extra_tokens` é ignorado quando o método `spark-attn` ou `vsa` está selecionado: o spark-attn substitui esses tokens pelo resumo por linha dos blocos não selecionados, e os pesos do VSA foram treinados com base em seu padrão esparso. Uma mensagem é registrada no log para o VSA.
- O método `vsa` requer um modelo MiniMax-H3 ou PAN2; qualquer outro modelo gera um erro. Se o modelo não tiver camadas `to_gate_compress`, o estágio fino é executado sem o ramo grosseiro e um aviso é registrado no log.
- `dense_blocks` é ignorado para modelos que não relatam índices de bloco, o que é indicado no log quando `verbose` está habilitado.
- `sink_conditioning` aplica-se apenas a modelos MiniMax-H3 que relatam um layout correspondente ao comprimento atual da sequência.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BlockSparseAttention/pt-BR.md)

---
**Source fingerprint (SHA-256):** `d105853ea084935d0086a0976b7c49b19d9b92243fcb24e39c9a89cb187f1bcf`
