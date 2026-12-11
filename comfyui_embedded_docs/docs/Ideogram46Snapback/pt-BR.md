# Ideogram 4.6 Snapback

O nó Ideogram 4.6 Snapback restaura, a partir da imagem de referência, os pixels que uma edição não alterou, para que as áreas inalteradas não sofram deriva em edições repetidas. Um pixel é considerado alterado quando sua diferença desfocada atinge `change_threshold`, e as áreas alteradas são mescladas de volta à edição com uma borda suavizada. O nó processa uma edição que já corresponde ao tamanho da referência e uma que corresponde ao tamanho da referência arredondado para baixo para múltiplos de 32, que primeiro é redimensionada de volta ao tamanho da referência; qualquer outro tamanho passa sem alterações. Os pixels inalterados são copiados da referência, exceto ao longo da borda suavizada ao redor das áreas alteradas, onde parte da edição permanece misturada.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagem` | A edição decodificada. | IMAGE | Sim | N/A |
| `referência` | A imagem que está sendo editada, ou seja, a primeira referência da edição. | IMAGE | Sim | N/A |
| `máscara` | Áreas que sempre mantêm os pixels editados. Um valor de máscara acima de 0,5 marca um pixel como alterado; com `shade_match` ativado, esses pixels mantêm a edição com deslocamento de cor, em vez de necessariamente suas cores originais. | MASK | Não | N/A |
| `change_threshold` | Diferença RGB média na escala de 0 a 255, medida após o desfoque, a partir da qual um pixel é considerado alterado (padrão: 15.0). Entrada avançada. | FLOAT | Sim | 0.0 a 255.0 (passo: 0.5) |
| `desfoque` | Sigma gaussiano, em pixels, da imagem de diferença medida antes do limite (padrão: 8.0). Entrada avançada. | FLOAT | Sim | 0.0 a 64.0 (passo: 0.5) |
| `suavização de borda` | Largura, em pixels, da mesclagem das áreas alteradas de volta para a referência (padrão: 60.0). Entrada avançada. | FLOAT | Sim | 0.0 a 512.0 (passo: 1.0) |
| `shade_match` | Desloca as cores da edição para corresponder à referência logo fora das áreas alteradas (padrão: True). Entrada avançada. | BOOLEAN | Sim | True<br>False |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `image` | A imagem editada com os pixels inalterados vindos da referência, exceto ao longo da borda suavizada ao redor das áreas alteradas, que mantém parte da edição. | IMAGE |

## Restrições e limitações

- Quando nenhum pixel atinge o limite e nenhuma máscara acima de 0,5 está conectada, a referência é retornada sem alterações.
- A correspondência de sombreamento precisa de mais de 50 pixels no anel ao redor das áreas alteradas; um anel de exatamente 50 pixels não recebe deslocamento de cor.
- A primeira imagem do lote de referência é usada para cada imagem do lote, e as máscaras são correspondidas por índice, com a última máscara reutilizada para imagens extras.
- Um `desfoque` grande falha em imagens pequenas: o kernel de desfoque tem cerca de `blur * 8 + 1` pixels de largura e seu preenchimento por reflexão precisa ser menor que a dimensão da imagem, então `desfoque` 64 em uma imagem 256×256 gera erro. Reduza `desfoque` nesses casos.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/pt-BR.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
