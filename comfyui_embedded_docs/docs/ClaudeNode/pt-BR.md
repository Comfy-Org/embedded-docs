# Anthropic Claude

Gera respostas de texto a partir dos modelos Claude da Anthropic. Forneça um prompt de texto e, opcionalmente, uma ou mais imagens para contexto multimodal, e o nó retorna a resposta de texto gerada pelo modelo.

## Entradas

As entradas são agrupadas em configurações comuns, configurações específicas do modelo que aparecem quando um modelo é selecionado e imagens de referência opcionais.

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo` | O modelo Claude usado para gerar a resposta. Selecionar um modelo revela as configurações específicas dele abaixo. | DYNAMIC_COMBO | Sim | `"Opus 5.6"`<br>`"Opus 5.5"`<br>`"Opus 5"`<br>`"Opus 4.8"`<br>`"Fable 5.2"`<br>`"Fable 5.1"`<br>`"Fable 5"`<br>`"Sonnet 5.6"`<br>`"Sonnet 5.5"`<br>`"Sonnet 5"`<br>`"Opus 4.7"`<br>`"Opus 4.6"`<br>`"Sonnet 4.6"`<br>`"Haiku 4.5"` |
| `prompt` | Entrada de texto para o modelo. (padrão: string vazia) | STRING | Sim | N/A |
| `seed` | O seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente do seed. (padrão: 0) | INT | Sim | 0 a 2147483647 |
| `system_prompt` | Instruções fundamentais que ditam o comportamento do modelo. (padrão: string vazia) | STRING | Não | N/A |

### Entradas do Opus 5.6, Opus 5.5, Opus 5, Fable 5.2, Fable 5.1, Fable 5 e Sonnet 5.6

Esses sete modelos compartilham as mesmas configurações. Eles não expõem uma configuração de temperatura, e o raciocínio está sempre ativado.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Número máximo de tokens a gerar (inclui tokens de raciocínio quando ativado). (padrão: 32768) | INT | Sim | 1024 a 64000 (Opus 5.6, Opus 5.5, Sonnet 5.6)<br>8192 a 64000 (Fable 5.2)<br>4096 a 64000 (Opus 5, Fable 5.1, Fable 5) |
| `reasoning_effort` | Esforço de raciocínio estendido. O raciocínio está sempre ativado para este modelo. (padrão: "high") | COMBO | Sim | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"max"` |

### Entradas do Opus 4.8, Sonnet 5.5 e Sonnet 5

Esses três modelos compartilham as mesmas configurações. Eles não expõem uma configuração de temperatura.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Número máximo de tokens a gerar (inclui tokens de raciocínio quando ativado). (padrão: 32768) | INT | Sim | 1024 a 64000 (Sonnet 5.5)<br>4096 a 64000 (Opus 4.8, Sonnet 5) |
| `reasoning_effort` | Esforço de raciocínio estendido. `"off"` desativa o raciocínio. (padrão: "off") | COMBO | Sim | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"max"` |

### Entradas do Opus 4.7, Opus 4.6 e Sonnet 4.6

Esses três modelos compartilham as mesmas configurações.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Número máximo de tokens a gerar (inclui tokens de raciocínio quando ativado). (padrão: 32768) | INT | Sim | 4096 a 64000 |
| `temperature` | Controla a aleatoriedade. 0.0 é determinístico, 1.0 é o mais aleatório. Ignorado para o Opus 4.7 e para qualquer modelo quando `reasoning_effort` está definido. (padrão: 1.0) | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |
| `reasoning_effort` | Esforço de raciocínio estendido. `"off"` desativa o raciocínio. (padrão: "off") | COMBO | Sim | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |

`reasoning_effort` oferece `"off"`, `"low"`, `"medium"` e `"high"` em todos os três modelos. Opus 4.7, Opus 4.6 e Sonnet 4.6 também aceitam `"max"`, e o Opus 4.7 também aceita `"xhigh"`.

### Entradas do Haiku 4.5

Este modelo não expõe uma configuração `reasoning_effort`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Número máximo de tokens a gerar (inclui tokens de raciocínio quando ativado). (padrão: 32768) | INT | Sim | 4096 a 64000 |
| `temperature` | Controla a aleatoriedade. 0.0 é determinístico, 1.0 é o mais aleatório. Ignorado para o Opus 4.7 e para qualquer modelo quando `reasoning_effort` está definido. (padrão: 1.0) | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |

### Entradas de referência

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagens` | Imagem(ns) opcional(is) a usar como contexto para o modelo. Até 20 imagens. Slot expansível: conecte 1 a 20 itens (`image_1` ... `image_20`). | IMAGE | Não | 0 a 20 imagens |

### Restrições de parâmetros

- **Limite de imagens:** Um máximo de 20 imagens pode ser fornecido por solicitação. Conectar mais de 20 imagens gera um erro.
- **Prompt obrigatório:** O prompt deve conter pelo menos um caractere não alfanumérico em branco. Um prompt vazio gera um erro de validação.
- **Comprimento do prompt:** O prompt é limitado a 500.000 caracteres e `system_prompt` a 100.000 caracteres; no Haiku 4.5, os limites são 100.000 e 20.000.
- **Tratamento da temperatura:** Quando o pensamento está ativado, a API da Anthropic exige que a temperatura não seja definida (o padrão é 1.0). Opus 5.6, Opus 5.5, Opus 5, Opus 4.8, Fable 5.2, Fable 5.1, Fable 5, Sonnet 5.6, Sonnet 5.5 e Sonnet 5 não expõem uma configuração de temperatura. O Opus 4.7 ignora `temperature`, e qualquer modelo com `reasoning_effort` definido com algo diferente de `"off"` também a ignora.
- **Comportamento de raciocínio/pensamento:** A configuração `reasoning_effort` controla se o pensamento está ativado. Opus 5.6, Opus 5.5, Opus 5, Fable 5.2, Fable 5.1, Fable 5 e Sonnet 5.6 têm o raciocínio sempre ativado. O Haiku 4.5 não oferece suporte a raciocínio. Quando o pensamento está ativado, o nó usa pensamento adaptativo, de modo que a Anthropic escolhe o orçamento de raciocínio para o esforço solicitado. Quando `reasoning_effort` é `"off"` no Sonnet 5.5, a solicitação usa pensamento `between_tools` em vez de pensamento desativado, de modo que a resposta ainda não contém raciocínio.
- **Mínimo de max tokens:** `max_tokens` aceita valores a partir de 1024 no Opus 5.6, Opus 5.5, Sonnet 5.6 e Sonnet 5.5, a partir de 8192 no Fable 5.2 e a partir de 4096 em todos os outros modelos.
- **Recusa por segurança:** Se o Claude se recusar a responder à solicitação por motivos de segurança, o nó gera um erro solicitando que você reformule o prompt ou tente um modelo diferente.
- **Texto de saída:** Blocos de pensamento e raciocínio não são incluídos na saída; apenas o texto gerado é retornado.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `output` | A resposta de texto gerada pelo modelo Claude. Blocos de pensamento/raciocínio não são incluídos. Se nenhum texto for gerado, retorna "Empty response from Claude model." | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ClaudeNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `935ff27baacfd0c12f25d6f44d50c106feeb6b2c3c84977d560f645360aea624`
