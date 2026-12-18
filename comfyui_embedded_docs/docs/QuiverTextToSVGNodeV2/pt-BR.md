# Texto para SVG do Quiver

Gere um gráfico vetorial escalável (SVG) a partir de um prompt de texto com o Quiver AI. Imagens de referência e instruções de estilo opcionais podem orientar a geração.

Selecionar um `model` revela os parâmetros específicos do modelo listados abaixo.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Faixa |
|-----------|-----------|---------------|-------------|-------|
| `modelo` | Modelo a usar para a geração de SVG. | DYNAMIC_COMBO | Sim | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `prompt` | Descrição em texto da saída SVG desejada. Deve conter pelo menos um caractere (padrão: vazio). | STRING | Sim | Qualquer texto |
| `instructions` | Orientação adicional de estilo ou formatação. Parâmetro avançado opcional (padrão: vazio). | STRING | Não | Qualquer texto |
| `reference_images` | Slot expansível: conecte uma ou mais imagens de referência opcionais (`ref_1`, `ref_2`, ...) que orientam a geração. O número máximo de imagens é 14. | IMAGE | Não | Até 14 |
| `width` | Largura da tela SVG de saída (viewBox), em unidades do usuário. Defina tanto `width` quanto `height` para controlar o tamanho e a proporção da saída; deixe qualquer um deles em 0 para permitir que o modelo escolha, o que geralmente gera uma tela quadrada. Parâmetro avançado (padrão: 0). | INT | Sim | 0 a 8192 |
| `height` | Altura da tela SVG de saída (viewBox), em unidades do usuário. Defina tanto `width` quanto `height` para controlar o tamanho e a proporção da saída; deixe qualquer um deles em 0 para permitir que o modelo escolha, o que geralmente gera uma tela quadrada. Parâmetro avançado (padrão: 0). | INT | Sim | 0 a 8192 |
| `seed` | Seed para determinar se o nó deve ser executado novamente; os resultados reais são não determinísticos independentemente do valor da seed. Este parâmetro tem funcionalidade de "controle após gerar" (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas específicas do modelo

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Faixa |
|-----------|-----------|---------------|-------------|-------|
| `reasoning_effort` | Quanto raciocínio o modelo gasta antes de desenhar. Níveis mais altos melhoram o detalhe e custam mais tokens. (padrão: `"high"`). | COMBO | Sim | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | Controle de aleatoriedade. Valores mais altos aumentam a aleatoriedade. Não usado pelos modelos `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Parâmetro avançado (padrão: 1.0). | FLOAT | Sim | 0.0 a 2.0 (passo 0.1) |
| `top_p` | Parâmetro de amostragem nucleus. Não usado pelos modelos `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Parâmetro avançado (padrão: 1.0). | FLOAT | Sim | 0.05 a 1.0 (passo 0.05) |
| `presence_penalty` | Penalidade de presença de tokens. Não usado pelos modelos `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Parâmetro avançado (padrão: 0.0). | FLOAT | Sim | -2.0 a 2.0 (passo 0.1) |

**Observação:** O número máximo de `reference_images` é 14. Deixe `width` ou `height` em 0 para permitir que o modelo escolha o tamanho da tela.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|---------------|-----------|---------------|
| `SVG` | A saída SVG gerada. | SVG |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverTextToSVGNodeV2/pt-BR.md)

---
**Source fingerprint (SHA-256):** `a76184592a0c3a24d2758056e0823d8aa8e2684c27659caa2ee1772131cf8d8c`
