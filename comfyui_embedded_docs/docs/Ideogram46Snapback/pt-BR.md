# Ideogram 4.6 Snapback

O nó Ideogram 4.6 Snapback restaura, a partir da imagem de referência, os pixels que uma edição não alterou, para que áreas inalteradas não sofram deriva ao longo de edições repetidas. As áreas alteradas são encontradas como uma diferença desfocada acima de `change_threshold` e mescladas de volta à edição com uma borda suavizada. Uma edição gerada no tamanho da referência arredondado para baixo para múltiplos de 32 é primeiro redimensionada de volta ao tamanho da referência; imagens de qualquer outro tamanho passam inalteradas.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `image` | A edição decodificada. | IMAGE | Sim | N/A |
| `reference` | A imagem sendo editada, ou seja, a primeira referência da edição. | IMAGE | Sim | N/A |
| `mask` | Áreas que sempre mantêm os pixels editados. | MASK | Não | N/A |
| `change_threshold` | Diferença média RGB na escala de 0 a 255, medida após o desfoque, a partir da qual um pixel é considerado alterado (padrão: 15.0). Entrada avançada. | FLOAT | Sim | 0.0 a 255.0 (passo: 0.5) |
| `blur` | Sigma gaussiano, em pixels, da imagem de diferença medida antes do limiar (padrão: 8.0). Entrada avançada. | FLOAT | Sim | 0.0 a 64.0 (passo: 0.5) |
| `feather` | Largura em pixels da mesclagem das áreas alteradas de volta para a referência (padrão: 60.0). Entrada avançada. | FLOAT | Sim | 0.0 a 512.0 (passo: 1.0) |
| `shade_match` | Desloca as cores da edição para corresponder à referência logo fora das áreas alteradas (padrão: True). Entrada avançada. | BOOLEAN | Sim | True<br>False |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `image` | A imagem editada com os pixels inalterados restaurados a partir da referência. | IMAGE |

## Restrições e limitações

- Quando nenhum pixel ultrapassa o limiar e nenhuma máscara está conectada, a referência é retornada inalterada.
- A correspondência de tons precisa de mais de 50 pixels no anel ao redor das áreas alteradas; regiões de alteração menores são mescladas sem o deslocamento de cor.
- A primeira imagem do lote de referência é usada para cada imagem do lote, e as máscaras são pareadas por índice, com a última máscara reutilizada para imagens extras.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/pt-BR.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
