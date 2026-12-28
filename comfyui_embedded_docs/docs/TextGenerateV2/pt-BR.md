# Gerar texto

O nó Generate Text usa um modelo CLIP para produzir texto a partir de um prompt. Diferentemente do nó mais antigo de anexo único, ele aceita pilhas expansíveis de imagens, vídeos e arquivos de áudio como contexto extra, permitindo alimentar um conjunto inteiro de referências em um único nó. Você controla o comprimento da saída, se a amostragem é usada e se o template de chat e o modo de raciocínio do próprio modelo são aplicados. Um estado de modelo conectado carrega uma conversa entre turnos.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
| --- | --- | --- | --- | --- |
| `clip` | O modelo CLIP usado para tokenizar o prompt e gerar o texto. | CLIP | Sim | - |
| `prompt` | O prompt que orienta a geração. Suporta múltiplas linhas e prompts dinâmicos (padrão: string vazia). | STRING | Sim | - |
| `imagens` | Grupo expansível de até 50 imagens, `image1` até `image50`, usado como contexto visual para o modelo. | AUTOGROW | Não | 0 a 50 imagens |
| `vídeos` | Grupo expansível de até 100 entradas de vídeo, `video1` até `video100`. Cada vídeo é um lote de quadros assumido como 24 FPS e subamostrado para a taxa de quadros do modelo internamente. | AUTOGROW | Não | 0 a 100 vídeos |
| `áudios` | Grupo expansível de até 100 entradas de áudio, `audio1` até `audio100`, usado como contexto de áudio para o modelo. | AUTOGROW | Não | 0 a 100 arquivos de áudio |
| `max_length` | Número máximo de tokens a gerar (padrão: 512). | INT | Sim | 1 a 32768 |
| `sampling_mode` | `on` realiza amostragem da saída e revela os parâmetros de amostragem abaixo. `off` gera de forma gulosa, sem amostragem aleatória. | DYNAMIC_COMBO | Sim | `"on"`<br>`"off"` |
| `pensamento` | Opera em modo de raciocínio se o modelo suportar (padrão: False). | BOOLEAN | Não | True ou False |
| `use_default_template` | Usa o prompt de sistema ou o template de chat embutido, caso o modelo tenha um (padrão: True). Parâmetro avançado. | BOOLEAN | Não | True ou False |
| `mtp` | Decodificação especulativa. `"auto"` usa MTP nativo adaptativo quando disponível ou, na falta dele, o drafter DFlash embutido quando presente, e adapta a profundidade e a largura do rascunho às correspondências de tokens e ao custo de execução observados, `"2"` a `"5"` fixam uma profundidade de rascunho constante, e os modos `tree` fixam tanto a largura quanto a profundidade. `"dflash8"` e `"dflash16"` fixam a largura de verificação do DFlash embutido, e `"dflash auto"` adapta entre eles. `"off"` usa geração comum. Os modos MTP nativos não têm efeito em checkpoints sem pesos MTP. `"dflash8"`, `"dflash16"` e `"dflash auto"` precisam de um checkpoint com um drafter DFlash e dão erro sem um (um drafter DFlash funciona mesmo sem um cabeçalho MTP nativo), e `"dflash16"` também precisa de um backend com suporte à verificação em 16 linhas. A saída amostrada difere da geração comum para a mesma seed (padrão: `"auto"`). | COMBO | Não | `"auto"`<br>`"off"`<br>`"dflash8"`<br>`"dflash16"`<br>`"dflash auto"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"tree2s1"`<br>`"tree2s2"`<br>`"tree3s1"`<br>`"tree4s1m8"` |
| `system_prompt` | Substitui o prompt de sistema no template de chat do modelo. Ignorado quando o template padrão não é usado. Conecte uma entrada STRING em vez de digitar no nó (padrão: vazio). | STRING | Não | - |
| `model_state` | Continua a conversa mantida por este estado de modelo e a estende com este turno. O prompt deve ser um único turno de texto. | MODEL_STATE | Não | - |

### Parâmetros de amostragem (quando `sampling_mode` é `"on"`)

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
| --- | --- | --- | --- | --- |
| `temperature` | Controla a aleatoriedade da saída. Valores mais baixos tornam a saída mais previsível, valores mais altos a tornam mais criativa (padrão: 0.7). | FLOAT | Sim | 0.01 a 2.0 |
| `top_k` | Limita o pool de amostragem aos K próximos tokens mais prováveis. Um valor de 0 desabilita o filtro (padrão: 64). | INT | Sim | 0 a 1000 |
| `top_p` | Amostragem por núcleo: mantém o menor conjunto de tokens mais prováveis cuja probabilidade cumulativa atinge este valor (padrão: 0.95). | FLOAT | Sim | 0.0 a 1.0 |
| `min_p` | Probabilidade mínima que um token deve atingir para permanecer no pool (padrão: 0.05). | FLOAT | Sim | 0.0 a 1.0 |
| `repetition_penalty` | Penaliza tokens que já foram gerados para reduzir repetições. Um valor de 1.0 não aplica penalidade (padrão: 1.05). | FLOAT | Sim | 0.0 a 5.0 |
| `presence_penalty` | Penaliza novos tokens com base em se eles já apareceram no texto até o momento, incentivando o modelo a mudar para novos tópicos (padrão: 0.0). | FLOAT | Sim | 0.0 a 5.0 |
| `seed` | Número usado para inicializar o gerador de números aleatórios para resultados reproduzíveis (padrão: 0). | INT | Sim | 0 a 18446744073709551615 |

**Nota:** Conecte um `model_state` retornado por um turno anterior ou por Save Model State para continuar uma conversa: o turno é anexado a esse estado e uma cópia é retornada, de modo que o mesmo estado pode ser reutilizado. Quando o estado já contém uma conversa, `system_prompt` não é enviado novamente.

**Nota:** Os parâmetros de amostragem acima só existem quando `sampling_mode` é `"on"`. Com `"off"`, o nó gera texto sem amostragem aleatória e os parâmetros ficam ocultos.

**Nota:** Quando a saída do modelo abre um bloco de raciocínio com `<think>`, o nó o divide: `generated_text` carrega a resposta e `thinking` carrega o raciocínio com a tag de abertura removida. Caso contrário, `generated_text` carrega tudo o que o modelo produziu e `thinking` fica vazio. Raciocínio interrompido por `max_length` permanece em `generated_text`.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `texto_gerado` | O texto que o modelo gerou, com qualquer bloco de raciocínio separado na saída `thinking`. | STRING |
| `raciocínio` | O bloco de raciocínio que o modelo produziu, com a tag de abertura `<think>` removida. Vazio quando o modelo não produziu bloco de raciocínio. | STRING |
| `model_state` | Uma cópia do estado de entrada estendida por este turno; a entrada permanece como estava. | MODEL_STATE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextGenerateV2/pt-BR.md)

---
**Source fingerprint (SHA-256):** `714f5044d4b47be63287151e9e2fe1f0986d69d1e92aaef0e47333e823aad287`
