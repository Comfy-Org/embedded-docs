# ACE Music Flash Generate ABC

Cria uma partitura de música em notação ABC a partir de uma descrição e de uma letra, juntamente com um plano YAML que descreve o arranjo. A partitura e o plano são retornados como texto editável, para que você possa lê-los, corrigi-los ou reescrevê-los antes de qualquer coisa ser renderizada, e ambos podem ser conectados ao nó ACE Music Flash Generate Music. O modelo de linguagem ACE Music v1 Flash escreve ambos, a menos que você forneça seu próprio plano, caso em que apenas a partitura é gerada.

## Entradas

Selecionar um `plan_mode` determina se o plano é escrito pelo modelo aqui ou obtido do texto que você fornece.

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Como o plano YAML é produzido: `generate` pede ao modelo de linguagem que escreva um plano; `use supplied plan` usa o plano que você escreve ou conecta. | DYNAMIC_COMBO | Não | `"generate"`<br>`"use supplied plan"` |
| `clip` | O modelo CLIP ACE Music Flash que tokeniza a descrição e a letra e decodifica a partitura e o plano gerados. | CLIP | Sim | N/A |
| `caption` | Descrição da música a ser escrita, por exemplo, gênero, clima, instrumentos e andamento. Oferece suporte a entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `lyrics` | A letra que será musicada. Oferece suporte a entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `duration` | Duração em segundos gravada no plano (padrão: 30). A música renderizada segue a entrada `duration` do ACE Music Flash Generate Music, portanto pode terminar antes desse valor. | FLOAT | Sim | 0.08 a 600 (passo 0.04) |
| `seed` | A semente aleatória que controla a geração (padrão: 0). | INT | Sim | 0 a 18446744073709551615 |
| `max_abc_tokens` | Número máximo de tokens na partitura ABC gerada (padrão: 8192). Configuração avançada. | INT | Sim | 1 a 8192 |
| `abc_temperature` | Temperatura de amostragem para o estágio da partitura. Valores mais baixos geram uma partitura mais previsível (padrão: 0.7). Configuração avançada opcional. | FLOAT | Não | 0.05 a 2.0 (passo 0.05) |
| `abc_top_k` | Número de tokens de maior probabilidade mantidos pelo estágio da partitura (padrão: 30). Configuração avançada opcional. | INT | Não | 1 a 1000 |
| `abc_top_p` | Probabilidade de amostragem de núcleo para o estágio da partitura (padrão: 0.9). Configuração avançada opcional. | FLOAT | Não | 0.01 a 1.0 (passo 0.01) |
| `abc_repetition_penalty` | Penalidade de repetição aplicada pelo estágio da partitura (padrão: 1.005). Configuração avançada opcional. | FLOAT | Não | 1.0 a 2.0 (passo 0.005) |
| `abc_penalty_window` | Número de tokens recentes verificados para repetição no estágio da partitura (padrão: 100). Zero desativa a penalidade. Configuração avançada opcional. | INT | Não | 0 a 100 |
| `loop_depth` | Número de passagens pelas camadas compartilhadas do modelo de linguagem para cada token gerado (padrão: 2). Configuração avançada opcional. | INT | Não | 1 a 20 |

### Entradas de geração do plano

Essas entradas aparecem quando `plan_mode` está definido como `generate`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura de amostragem para o estágio do plano (padrão: 1.0). | FLOAT | Não | 0.05 a 2.0 (passo 0.05) |
| `plan_top_k` | Número de tokens de maior probabilidade mantidos pelo estágio do plano (padrão: 30). | INT | Não | 1 a 1000 |
| `plan_top_p` | Probabilidade de amostragem de núcleo para o estágio do plano (padrão: 0.9). | FLOAT | Não | 0.01 a 1.0 (passo 0.01) |
| `plan_repetition_penalty` | Penalidade de repetição aplicada pelo estágio do plano (padrão: 1.0). | FLOAT | Não | 1.0 a 2.0 (passo 0.005) |
| `plan_penalty_window` | Número de tokens recentes verificados para repetição no estágio do plano (padrão: 0). Zero desativa a penalidade. | INT | Não | 0 a 100 |

### Entradas do plano fornecido

Essas entradas aparecem quando `plan_mode` está definido como `use supplied plan`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan` | O plano YAML a ser usado. Escreva-o como YAML em estilo de bloco sem um marcador de fim de documento (`...`), porque um mapeamento de fluxo de linha única ou um `...` ao final falha assim que a linha `duration:` é adicionada; ou conecte a saída `plan` de um nó ACE Music Flash Generate ABC separado, pois conectar a saída deste próprio nó cria um ciclo de dependência. Deixe-o vazio e o modelo escreverá um plano em vez disso. A entrada `duration` substitui qualquer linha `duration:` no plano (padrão: vazio). | STRING | Não | Texto multilinha |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `abc` | A partitura gerada em notação ABC. Edite-a ou conecte-a à entrada `abc` do ACE Music Flash Generate Music. | STRING |
| `plan` | O plano usado para a música, com sua linha `duration:` definida como a entrada `duration` deste nó. No modo `generate`, ou quando um plano fornecido está vazio, o modelo de linguagem o escreve; caso contrário, é o plano que você forneceu. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/pt-BR.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
