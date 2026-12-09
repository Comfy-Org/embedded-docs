# Expressão Matemática

O nó ComfyMathExpression avalia uma fórmula matemática que você escreve como texto. A fórmula pode referenciar os valores de entrada do nó usando nomes de letras como `a`, `b`, `c`, e você pode adicionar quantos valores de entrada forem necessários por meio do grupo expansível `values`. O resultado do cálculo é retornado simultaneamente como um número de ponto flutuante, um inteiro e um valor booleano.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `expressão` | A fórmula matemática a ser avaliada, escrita como texto (por exemplo, `a + b`), usando os nomes de letras dos valores de entrada como variáveis. Entrada multilinha. (padrão: "a + b") | STRING | Sim | N/A |
| `valores` | Grupo expansível de valores de entrada que fornece as variáveis para a expressão. Cada valor adicionado ao grupo recebe automaticamente o próximo nome de letra minúscula começando em `a` (`a`, `b`, `c`, ...), e esse nome pode então ser usado dentro de `expression`. Cada item aceita um número (INT ou FLOAT) ou um booleano (TRUE/FALSE). Nenhum valor precisa ser conectado: o grupo mostra um slot por padrão e a expressão também pode usar apenas constantes. | FLOAT, INT, BOOLEAN | Não | 0 a 26 valores, nomeados `a` a `z` |

### Observações e restrições

- `expression` não pode estar vazia nem conter apenas espaços em branco.
- A expressão deve ser avaliada para um resultado numérico (INT ou FLOAT) ou um resultado booleano (TRUE/FALSE). Resultados booleanos são tratados como 1 para TRUE e 0 para FALSE. Se o resultado for de um tipo diferente, como texto, o nó gera um erro.
- O resultado numérico deve ser finito e conversível para ponto flutuante. Resultados muito grandes ou não finitos causam um erro.
- O conjunto completo de valores de entrada também está disponível dentro da expressão sob o nome de variável `values` (como uma lista), então expressões como `sum(values)` são possíveis.
- As seguintes funções matemáticas estão disponíveis dentro da expressão: `sum`, `min`, `max`, `abs`, `round`, `pow`, `sqrt`, `ceil`, `floor`, `log`, `log2`, `log10`, `sin`, `cos`, `tan`, `int`, `float`.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `FLOAT` | O resultado da expressão como um número de ponto flutuante. | FLOAT |
| `INT` | O resultado da expressão convertido para um inteiro, com a parte decimal truncada. | INT |
| `BOOL` | O resultado convertido para um valor booleano: TRUE quando o resultado numérico não for zero, FALSE quando for zero. | BOOLEAN |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ComfyMathExpression/pt-BR.md)

---
**Source fingerprint (SHA-256):** `d4990b34d636aed487ed8de1e2d6a2b853c320fc7ae13deb97081e1a6d9b81e4`
