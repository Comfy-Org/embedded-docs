# Rodin 3D Gen-2.5 - Imagem para 3D

## Visão geral

Este nó gera um modelo 3D a partir de uma a cinco imagens de referência usando a API do Rodin Gen-2.5. Você pode escolher entre os modos de qualidade Fast, Regular ou Extreme-High para equilibrar a velocidade de geração e o custo.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagens` | Uma a cinco imagens de entrada. A primeira imagem é usada para materiais quando várias imagens são fornecidas. | IMAGE | Sim | 1 a 5 imagens |
| `modo` | O modo de qualidade da geração. Modos de qualidade mais altos produzem melhores resultados, mas custam mais. | COMBO | Sim | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `material` | O tipo de material do modelo 3D gerado. | COMBO | Sim | `"PBR"`<br>`"Matte"` |
| `formato_arquivo_geometria` | O formato de arquivo de saída para a geometria do modelo 3D. | COMBO | Sim | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `modo_textura` | O modo de geração de textura. "Original" preserva as texturas de entrada, "Clean" as remove, e "Style" aplica uma textura estilizada. | COMBO | Sim | `"Original"`<br>`"Clean"`<br>`"Style"` |
| `semente` | Uma semente aleatória para resultados reproduzíveis. Use a mesma semente para obter a mesma saída. | INT | Sim | 0 a 2147483647 |
| `TAPose` | Se deve aplicar T-pose ao modelo gerado. | BOOLEAN | Sim | True / False |
| `textura_hd` | Se deve gerar um mapa de textura em alta definição. | BOOLEAN | Sim | True / False |
| `remover_iluminação_textura` | Se deve remover a iluminação das imagens de entrada antes da geração de textura. | BOOLEAN | Sim | True / False |
| `preservar_alpha_original` | Se deve usar o canal alfa original das imagens de entrada. | BOOLEAN | Sim | True / False |
| `addon_highpack` | Se deve gerar uma versão de alto polígono do modelo, além da versão padrão. | BOOLEAN | Sim | True / False |
| `largura_bbox` | A largura da caixa delimitadora do modelo gerado em centímetros. | INT | Sim | 1 a 1000 |
| `altura_bbox` | A altura da caixa delimitadora do modelo gerado em centímetros. | INT | Sim | 1 a 1000 |
| `comprimento_bbox` | O comprimento da caixa delimitadora do modelo gerado em centímetros. | INT | Sim | 1 a 1000 |
| `altura_cm` | A altura do modelo gerado em centímetros. | INT | Sim | 1 a 300 |

**Nota sobre a contagem de imagens:** O nó aceita entre 1 e 5 imagens. Se você fornecer um lote de imagens (por exemplo, um lote de 4 imagens), cada imagem do lote será tratada como uma imagem de entrada separada. Fornecer mais de 5 imagens resultará em erro.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `arquivo_modelo` | O arquivo do modelo 3D gerado no formato de geometria selecionado. | FILE3D |
| `rodin_task_id` | O ID da tarefa desta geração. Passe-o para um nó Rodin posterior que aceite um `rodin_task_id` em vez de fazer upload do arquivo do modelo novamente. | RODIN_TASK_ID, STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Image/pt-BR.md)

---
**Source fingerprint (SHA-256):** `0b61e4282c24ac517661af110137ffeadd874b06069672e8c8f46c2a79fa9c63`
