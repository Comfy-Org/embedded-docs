# Rodin 3D Gen-2.5 - Texto para 3D

## Visão Geral

Gere um modelo 3D a partir de um prompt de texto usando a API Rodin Gen-2.5. Você pode escolher entre diferentes modos de qualidade (Fast, Regular ou Extreme-High) para equilibrar a velocidade de geração e a qualidade da saída.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `prompt` | Prompt de texto para o modelo 3D. | STRING | Sim | 1 a 1024 caracteres |
| `modo` | O modo de qualidade e velocidade de geração. "Fast" é o mais rápido, "Extreme-High" produz a maior qualidade, mas leva mais tempo. | COMBO | Sim | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `material` | O estilo de material para o modelo 3D gerado. | COMBO | Sim | `"PBR"`<br>`"Matte"`<br>`"Shiny"` |
| `formato_arquivo_geometria` | O formato de arquivo para o modelo 3D de saída. | COMBO | Sim | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `modo_textura` | Modo de geração de texturas. "None" não produz texturas, "Generated" cria texturas padrão, "Generated+HD" cria texturas de alta definição. | COMBO | Sim | `"None"`<br>`"Generated"`<br>`"Generated+HD"` |
| `semente` | Semente aleatória para resultados reproduzíveis. Usar a mesma semente com as mesmas entradas produzirá a mesma saída. | INT | Sim | 0 a 2147483647 |
| `TAPose` | Se deve aplicar T-pose (braços estendidos) ao modelo gerado. | BOOLEAN | Sim | True / False |
| `textura_hd` | Se deve gerar texturas de alta definição para o modelo. | BOOLEAN | Sim | True / False |
| `remover_iluminação_textura` | Se deve aplicar texture delight (qualidade de textura aprimorada) ao modelo. | BOOLEAN | Sim | True / False |
| `addon_highpack` | Se deve gerar uma versão de alto polígono do modelo além da versão padrão. | BOOLEAN | Sim | True / False |
| `largura_bbox` | A largura da caixa delimitadora em unidades de mundo. | INT | Sim | 1 a 1000 |
| `altura_bbox` | A altura da caixa delimitadora em unidades de mundo. | INT | Sim | 1 a 1000 |
| `comprimento_bbox` | O comprimento da caixa delimitadora em unidades de mundo. | INT | Sim | 1 a 1000 |
| `altura_cm` | A altura do modelo gerado em centímetros. | INT | Sim | 1 a 300 |

**Nota:** O parâmetro `prompt` deve ter entre 1 e 1024 caracteres. O parâmetro `seed` é definido como 0 (aleatório) por padrão, se não especificado.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|---------------|-----------|---------------|
| `arquivo_modelo` | O arquivo de modelo 3D gerado no formato especificado. | FILE3DANY |
| `rodin_task_id` | O ID da tarefa desta geração. Passe-o para um nó Rodin posterior que aceite um `rodin_task_id` em vez de enviar o arquivo de modelo novamente. | RODIN_TASK_ID, STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Text/pt-BR.md)

---
**Source fingerprint (SHA-256):** `906963b189eb1088346644e350079796874d1d1ddc4ae6ef00395a47582ac173`
