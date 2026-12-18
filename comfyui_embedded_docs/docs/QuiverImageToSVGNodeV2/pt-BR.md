# Imagem para SVG do Quiver

Vectorize uma imagem raster em um gráfico vetorial escalável (SVG) com o Quiver AI. A imagem é enviada para a API do Quiver AI, que retorna o resultado vetorizado.

Selecionar um `model` revela os parâmetros específicos do modelo listados abaixo.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo` | Modelo a usar para a vetorização em SVG. | DYNAMIC_COMBO | Sim | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `image` | Imagem de entrada a vetorizar. | IMAGE | Sim | N/A |
| `auto_crop` | Recorta automaticamente para o sujeito dominante. Parâmetro avançado (padrão: False). | BOOLEAN | Sim | `True`<br>`False` |
| `target_size` | Redimensionamento quadrado aplicado à imagem de entrada antes da vetorização, em pixels. 0 mantém o tamanho de origem, que vetoriza de forma mais limpa do que forçar um redimensionamento; qualquer outro valor abaixo de 128 é ajustado para 128. Isso não define a tela de saída; use `width` e `height` para isso. Parâmetro avançado (padrão: 0). | INT | Sim | 0 a 4096 |
| `width` | Largura da tela do SVG de saída (viewBox), em unidades do usuário. Defina tanto `width` quanto `height` para controlar o tamanho e a proporção da saída; deixe qualquer um deles em 0 para permitir que o modelo escolha, o que geralmente resulta em uma tela quadrada. Parâmetro avançado (padrão: 0). | INT | Sim | 0 a 8192 |
| `height` | Altura da tela do SVG de saída (viewBox), em unidades do usuário. Defina tanto `width` quanto `height` para controlar o tamanho e a proporção da saída; deixe qualquer um deles em 0 para permitir que o modelo escolha, o que geralmente resulta em uma tela quadrada. Parâmetro avançado (padrão: 0). | INT | Sim | 0 a 8192 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; os resultados reais não são determinísticos, independentemente do valor da semente. Este parâmetro possui funcionalidade de "control after generate" (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas específicas do modelo

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `reasoning_effort` | Quanto raciocínio o modelo despende antes de desenhar. Níveis mais altos melhoram o detalhe e custam mais tokens. (padrão: `"high"`). | COMBO | Sim | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | Controle de aleatoriedade. Valores mais altos aumentam a aleatoriedade. Não usado pelos modelos `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Parâmetro avançado (padrão: 1.0). | FLOAT | Sim | 0.0 a 2.0 (passo: 0.1) |
| `top_p` | Parâmetro de amostragem de núcleo. Não usado pelos modelos `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Parâmetro avançado (padrão: 1.0). | FLOAT | Sim | 0.05 a 1.0 (passo: 0.05) |
| `presence_penalty` | Penalidade de presença de tokens. Não usado pelos modelos `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Parâmetro avançado (padrão: 0.0). | FLOAT | Sim | -2.0 a 2.0 (passo: 0.1) |

**Nota:** `target_size` é aplicado antes da vetorização e não altera a tela de saída. Deixe `width` ou `height` em 0 para permitir que o modelo escolha o tamanho da tela.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `SVG` | A saída SVG vetorizada. | SVG |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverImageToSVGNodeV2/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3531975fd46f5514e6d13b73bbbda413b7a08d8e36afeea73945ae7ea68d7216`
