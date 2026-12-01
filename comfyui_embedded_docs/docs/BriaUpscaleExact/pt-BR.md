# Bria Upscale Exact

Amplie uma imagem em até 4x com o Bria Upscale Exact, que preserva os detalhes originais em vez de inventar novas texturas. São aceitas entradas de até 16,8 megapixels e o resultado pode chegar a 70 megapixels.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Faixa |
|-----------|-------------|-----------|----------|-------|
| `image` | A imagem a ser ampliada. Exatamente uma imagem por execução; um lote é rejeitado. | IMAGE | Sim | Imagem única |
| `upscale_factor` | Fator pelo qual a largura e a altura da imagem são multiplicadas individualmente. A saída é limitada a 70 megapixels. (padrão: 2.0) | FLOAT | Sim | 1.0 a 4.0 (passo 0.1) |
| `seed` | A seed controla os detalhes finos que o modelo adiciona; a mesma seed, imagem e configurações produzem o mesmo resultado. (padrão: 42) | INT | Sim | 1 a 4294967295 |
| `auto_downscale` | Reduz o fator quando a saída ultrapassaria 70 megapixels e reduz primeiro a escala de imagens acima de 16,8 megapixels. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `moderation` | Configurações de moderação. Definir como `"true"` revela `visual_input_moderation` e `visual_output_moderation`, ambos desativados por padrão. | DYNAMIC_COMBO | Sim | `"false"`<br>`"true"` |

Quando `moderation` é definido como `"true"`, duas subopções aparecem:

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Faixa |
|-----------|-------------|-----------|----------|-------|
| `visual_input_moderation` | Ativa a moderação da Bria para a imagem enviada; imagens bloqueadas são rejeitadas durante o processamento. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `visual_output_moderation` | Modera a imagem ampliada antes de ela ser retornada. (padrão: False) | BOOLEAN | Sim | True<br>False |

**Restrições:**

* A entrada de imagem deve conter exatamente uma imagem. Conecte uma única imagem, não um lote.
* O lado menor da imagem deve ter pelo menos 256 pixels, e a proporção pode ser no máximo 15,9:1. Corte imagens extremamente alongadas primeiro; caso contrário, o nó interrompe com um erro.
* Imagens maiores que 16,8 megapixels (4096x4096) geram um erro, a menos que `auto_downscale` esteja ativado; nesse caso, a imagem é reduzida em escala antes da ampliação.
* Um resultado maior que 70 megapixels gera um erro, a menos que `auto_downscale` esteja ativado; nesse caso, o fator é reduzido automaticamente.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `IMAGE` | A imagem ampliada. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BriaUpscaleExact/pt-BR.md)

---
**Source fingerprint (SHA-256):** `742dea806e8fd2ac108a17f4e9c75498b26eff92c4982de7b4b7ecbb4e6253a8`
