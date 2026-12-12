# ACE Music Flash Generate Music

Transforma uma descrição e letras em condicionamento de áudio para o modelo ACE Music v1 Flash, gerando tokens de música a partir do texto e informando quantos segundos de áudio esses tokens cobrem. O condicionamento e o comprimento retornado alimentam o caminho de amostragem: conecte `seconds` a Empty ACE Music Flash Latent Audio para que o latent vazio corresponda à música gerada.

## Entradas

Selecionar um `plan_mode` determina se o plano de arranjo é escrito pelo modelo aqui ou obtido do texto que você fornece.

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Como o plano YAML é produzido: `generate` pede ao modelo de linguagem para escrever um plano, `use supplied plan` usa o plano que você escreve ou conecta em vez disso. | DYNAMIC_COMBO | Não | `"generate"`<br>`"use supplied plan"` |
| `clip` | O modelo CLIP do ACE Music Flash que tokeniza a descrição, as letras e a partitura, e codifica os tokens de música gerados. | CLIP | Sim | N/A |
| `caption` | Descrição da música a gerar, por exemplo gênero, clima, instrumentos e andamento. Suporta entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `lyrics` | As letras a serem cantadas. Suporta entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `duration` | Duração máxima em segundos. A música pode terminar antes (padrão: 30). | FLOAT | Sim | 0.08 a 600 (passo: 0.04) |
| `seed` | A semente aleatória que controla a geração (padrão: 0). | INT | Sim | 0 a 18446744073709551615 |
| `use_abc` | Gera uma partitura aqui se a entrada ABC estiver vazia (padrão: False). Configuração avançada. | BOOLEAN | Sim | True<br>False |
| `abc` | Conecte a partitura de Generate ABC, cole uma partitura ou deixe vazio. Com `use_abc` ativado, uma entrada vazia faz o nó gerar uma partitura aqui; com `use_abc` desativado, uma entrada vazia fornece música sem partitura (padrão: vazio). | STRING | Não | Texto multilinha |
| `music_temperature` | Temperatura de amostragem para o estágio de música. Valores menores produzem música mais previsível (padrão: 1.0). Configuração avançada opcional. | FLOAT | Não | 0.05 a 2.0 (passo: 0.05) |
| `music_top_k` | Número de tokens de maior probabilidade mantidos pelo estágio de música (padrão: 100). Configuração avançada opcional. | INT | Não | 1 a 1000 |
| `music_top_p` | Probabilidade de amostragem de núcleo para o estágio de música (padrão: 0.95). Configuração avançada opcional. | FLOAT | Não | 0.01 a 1.0 (passo: 0.01) |
| `music_repetition_penalty` | Penalidade de repetição aplicada pelo estágio de música (padrão: 1.2). Configuração avançada opcional. | FLOAT | Não | 1.0 a 2.0 (passo: 0.005) |
| `music_penalty_window` | Número de tokens recentes verificados quanto a repetição no estágio de música (padrão: 50). Zero desativa a penalidade. Configuração avançada opcional. | INT | Não | 0 a 100 |
| `abc_temperature` | Temperatura de amostragem para o estágio de partitura, usada quando uma partitura é gerada aqui (padrão: 0.7). Configuração avançada opcional. | FLOAT | Não | 0.05 a 2.0 (passo: 0.05) |
| `abc_top_k` | Número de tokens de maior probabilidade mantidos pelo estágio de partitura (padrão: 30). Configuração avançada opcional. | INT | Não | 1 a 1000 |
| `abc_top_p` | Probabilidade de amostragem de núcleo para o estágio de partitura (padrão: 0.9). Configuração avançada opcional. | FLOAT | Não | 0.01 a 1.0 (passo: 0.01) |
| `abc_repetition_penalty` | Penalidade de repetição aplicada pelo estágio de partitura (padrão: 1.005). Configuração avançada opcional. | FLOAT | Não | 1.0 a 2.0 (passo: 0.005) |
| `abc_penalty_window` | Número de tokens recentes verificados quanto a repetição no estágio de partitura (padrão: 100). Zero desativa a penalidade. Configuração avançada opcional. | INT | Não | 0 a 100 |
| `loop_depth` | Número de passagens pelas camadas compartilhadas do modelo de linguagem para cada token gerado (padrão: 2). Configuração avançada opcional. | INT | Não | 1 a 20 |

### Entradas de geração do plano

Essas entradas aparecem quando `plan_mode` está definido como `generate`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura de amostragem para o estágio de plano (padrão: 1.0). | FLOAT | Não | 0.05 a 2.0 (passo: 0.05) |
| `plan_top_k` | Número de tokens de maior probabilidade mantidos pelo estágio de plano (padrão: 30). | INT | Não | 1 a 1000 |
| `plan_top_p` | Probabilidade de amostragem de núcleo para o estágio de plano (padrão: 0.9). | FLOAT | Não | 0.01 a 1.0 (passo: 0.01) |
| `plan_repetition_penalty` | Penalidade de repetição aplicada pelo estágio de plano (padrão: 1.0). | FLOAT | Não | 1.0 a 2.0 (passo: 0.005) |
| `plan_penalty_window` | Número de tokens recentes verificados quanto a repetição no estágio de plano (padrão: 0). Zero desativa a penalidade. | INT | Não | 0 a 100 |

### Entradas de uso do plano fornecido

Essas entradas aparecem quando `plan_mode` está definido como `use supplied plan`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `plan` | O plano YAML a usar. Escreva-o como YAML em estilo de bloco, sem um marcador de fim de documento (`...`), porque um mapeamento de fluxo em linha única ou um `...` no final falha quando a linha `duration:` é adicionada, ou conecte a saída `plan` de ACE Music Flash Generate ABC. Deixe-o vazio e o modelo escreverá um plano em vez disso. A entrada `duration` substitui qualquer linha `duration:` no plano, seja o plano fornecido ou gerado (padrão: vazio). | STRING | Não | Texto multilinha |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `CONDITIONING` | O condicionamento de áudio que contém os tokens de música gerados para o modelo. | CONDITIONING |
| `seconds` | Comprimento da música gerada em segundos, calculado a partir do número de códigos de áudio gerados. | FLOAT |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/pt-BR.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
