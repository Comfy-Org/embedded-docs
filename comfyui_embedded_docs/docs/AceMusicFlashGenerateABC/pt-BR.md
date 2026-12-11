# ACE Music Flash Generate ABC

Cria uma partitura de música em notação ABC e um plano YAML que descreve o arranjo, ambos escritos pelo modelo de linguagem ACE Music v1 Flash a partir de uma legenda e de uma letra. As duas saídas são retornadas como texto editável, para que você possa lê-las, corrigi-las ou reescrevê-las antes que qualquer coisa seja renderizada, e ambas podem ser conectadas ao nó ACE Music Flash Generate Music.

## Entradas

A seleção de `plan_mode` determina se o plano é escrito pelo modelo aqui ou obtido a partir do texto que você fornecer.

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Como o plano YAML é produzido: `generate` pede ao modelo de linguagem que escreva um plano; `use supplied plan` usa o plano que você escrever ou conectar em vez disso. | DYNAMIC_COMBO | Não | `"generate"`<br>`"use supplied plan"` |
| `clip` | O modelo CLIP do ACE Music Flash que tokeniza a legenda e a letra e decodifica a partitura e o plano gerados. | CLIP | Sim | N/A |
| `caption` | Descrição da música a ser escrita, por exemplo gênero, clima, instrumentos e andamento. Oferece suporte a entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `lyrics` | A letra a ser musicada. Oferece suporte a entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `duration` | Duração da música em segundos (padrão: 30). | FLOAT | Sim | 0.08 a 600 (passo 0.04) |
| `seed` | A semente aleatória que controla a geração (padrão: 0). | INT | Sim | 0 a 18446744073709551615 |
| `max_abc_tokens` | Número máximo de tokens na partitura ABC gerada (padrão: 8192). Configuração avançada. | INT | Sim | 1 a 8192 |
| `abc_temperature` | Temperatura de amostragem para o estágio da partitura. Valores menores produzem uma partitura mais previsível (padrão: 0.7). Configuração avançada opcional. | FLOAT | Não | 0.05 a 2.0 (passo 0.05) |
| `abc_top_k` | Número de tokens de maior probabilidade mantidos pelo estágio da partitura (padrão: 30). Configuração avançada opcional. | INT | Não | 1 a 1000 |
| `abc_top_p` | Probabilidade de amostragem nucleus para o estágio da partitura (padrão: 0.9). Configuração avançada opcional. | FLOAT | Não | 0.01 a 1.0 (passo 0.01) |
| `abc_repetition_penalty` | Penalidade de repetição aplicada pelo estágio da partitura (padrão: 1.005). Configuração avançada opcional. | FLOAT | Não | 1.0 a 2.0 (passo 0.005) |
| `abc_penalty_window` | Número de tokens recentes verificados quanto a repetição no estágio da partitura (padrão: 100). Zero desativa a penalidade. Configuração avançada opcional. | INT | Não | 0 a 100 |
| `loop_depth` | Número de passagens pelas camadas compartilhadas do modelo de linguagem para cada token gerado (padrão: 2). Configuração avançada opcional. | INT | Não | 1 a 20 |

### Entradas de geração do plano

Essas entradas aparecem quando `plan_mode` está definido como `generate`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura de amostragem para o estágio do plano (padrão: 1.0). | FLOAT | Não | 0.05 a 2.0 (passo 0.05) |
| `plan_top_k` | Número de tokens de maior probabilidade mantidos pelo estágio do plano (padrão: 30). | INT | Não | 1 a 1000 |
| `plan_top_p` | Probabilidade de amostragem nucleus para o estágio do plano (padrão: 0.9). | FLOAT | Não | 0.01 a 1.0 (passo 0.01) |
| `plan_repetition_penalty` | Penalidade de repetição aplicada pelo estágio do plano (padrão: 1.0). | FLOAT | Não | 1.0 a 2.0 (passo 0.005) |
| `plan_penalty_window` | Número de tokens recentes verificados quanto a repetição no estágio do plano (padrão: 0). Zero desativa a penalidade. | INT | Não | 0 a 100 |

### Entradas de uso do plano fornecido

Essas entradas aparecem quando `plan_mode` está definido como `use supplied plan`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan` | O plano YAML a usar. Escreva um, ou conecte a saída `plan` de um nó ACE Music Flash Generate ABC separado, porque conectar a própria saída deste nó cria um ciclo de dependência. Deixe vazio e o modelo escreverá um plano em vez disso. A entrada `duration` substitui qualquer linha `duration:` escrita no plano (padrão: vazio). | STRING | Não | Texto multilinha |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `abc` | A partitura gerada em notação ABC. Edite-a ou conecte-a à entrada `abc` de ACE Music Flash Generate Music. | STRING |
| `plan` | O plano usado para a música. No modo `generate`, o modelo de linguagem o escreve; no modo `use supplied plan`, é o plano que você forneceu, com sua linha `duration:` definida para o `duration` deste nó. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/pt-BR.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
