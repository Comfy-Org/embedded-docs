# Deslocar Imagem

Desloca uma imagem com retorno circular nas bordas e, opcionalmente, a repete em uma grade, para verificar se uma textura se repete sem emendas. O conteúdo que sai por uma borda retorna pela borda oposta.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | Imagem a ser deslocada. | IMAGE | Sim | Imagem única |
| `unit` | Deslocamento como porcentagem do tamanho da imagem ou em pixels. Selecionar uma unidade revela suas entradas `offset_x` e `offset_y`. | DYNAMIC_COMBO | Sim | `"percent"`<br>`"pixels"` |
| `repeat_x` | Número de cópias unidas lado a lado (padrão: 1). | INT | Sim | 1 a 16 |
| `repeat_y` | Número de cópias unidas de cima para baixo (padrão: 1). | INT | Sim | 1 a 16 |

### Entradas em porcentagem

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `offset_x` | Deslocamento horizontal como porcentagem da largura da imagem (padrão: 50.0). Arredondado para pixels inteiros quando aplicado. | FLOAT | Sim | -100.0 a 100.0 (passo 1.0) |
| `offset_y` | Deslocamento vertical como porcentagem da altura da imagem (padrão: 50.0). Arredondado para pixels inteiros quando aplicado. | FLOAT | Sim | -100.0 a 100.0 (passo 1.0) |

### Entradas em pixels

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `offset_x` | Deslocamento horizontal em pixels (padrão: 0). | INT | Sim | -16384 a 16384 |
| `offset_y` | Deslocamento vertical em pixels (padrão: 0). | INT | Sim | -16384 a 16384 |

**Nota:** Um deslocamento de 50 por cento move as bordas da imagem para o centro do quadro, a maneira usual de procurar emendas. Defina `repeat_x` e `repeat_y` acima de 1 para ver várias repetições de uma vez.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `image` | A imagem deslocada, repetida `repeat_x` vezes na horizontal e `repeat_y` vezes na vertical. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageOffset/pt-BR.md)

---
**Source fingerprint (SHA-256):** `36a6178f329b0dee377e23e2cda7df69483e90a95b1c9b33fb8a9c891d9be8af`
