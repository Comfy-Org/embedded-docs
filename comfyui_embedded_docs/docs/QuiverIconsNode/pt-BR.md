# Quiver Icon Set

Gere um conjunto coordenado de SVGs de ícone a partir de um único briefing de estilo compartilhado usando o Quiver AI. Liste um assunto por linha, descreva a aparência uma vez, e o nó retorna um SVG por assunto desenhado com sucesso na ordem em que os assuntos foram listados. Imagens de referência de estilo opcionais, um id de estilo salvo e os widgets de estilo (cores, largura do traço, terminação de linha, estilo de preenchimento) mantêm os ícones consistentes entre execuções.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `style_reference_images` | Slot expansível: conecte um ou mais ícones existentes opcionais (`ref_1`, `ref_2`, ...) cujo estilo o conjunto copia. | IMAGE | Não | 0 a 14 imagens |
| `subjects` | Um assunto de ícone por linha, até 9. Os assuntos devem ser diferentes entre si; linhas em branco são ignoradas. | STRING | Sim | Texto multilinha |
| `model` | Modelo com o qual desenhar o conjunto. `"arrow-2.5-telos"` raciocina mais sobre a estrutura e mantém melhor os detalhes em ícones complexos, por aproximadamente 50% mais. (padrão: `"arrow-2.5"`) | COMBO | Sim | `"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `style_prompt` | A aparência compartilhada por todos os ícones do conjunto, como espessura do traço, terminações de linha, cantos, cor e quanto detalhe usar. (padrão: vazio) | STRING | Não | Texto multilinha |
| `style_ref` | Um id de estilo salvo de uma execução anterior, para desenhar novos assuntos nesse mesmo estilo. Tem precedência sobre o prompt de estilo, as imagens de referência e os widgets de estilo abaixo. (padrão: vazio) | STRING | Não | - |
| `save_style` | Peça ao Quiver para salvar o estilo desta execução e retornar seu id, para que execuções posteriores possam estender o conjunto. Sujeito à política de armazenamento da sua organização Quiver. (padrão: False) | BOOLEAN | Não | `True`<br>`False` |
| `colors` | Cores hexadecimais separadas por vírgula a partir das quais o conjunto deve ser desenhado, como `#0f172a, #f97316`. Deixe vazio para permitir que o modelo escolha. (padrão: vazio) | STRING | Não | - |
| `stroke_width` | Largura exata do traço para cada contorno, em unidades do usuário. 0 permite que o modelo escolha. (padrão: 0) | FLOAT | Não | 0.0 a 1000.0 (passo: 0.25) |
| `line_cap` | Como as terminações abertas dos traços são desenhadas. (padrão: `"default"`) | COMBO | Não | `"default"`<br>`"butt"`<br>`"round"`<br>`"square"` |
| `fill_style` | Se os ícones são desenhados como contornos ou como formas preenchidas. (padrão: `"default"`) | COMBO | Não | `"default"`<br>`"outline"`<br>`"solid"` |
| `width` | Largura da tela SVG de saída (viewBox), em unidades do usuário. Defina tanto `width` quanto `height` para controlar o tamanho e a proporção da saída; deixe qualquer um deles em 0 para permitir que o modelo escolha, o que geralmente resulta em uma tela quadrada. Parâmetro avançado (padrão: 0). | INT | Não | 0 a 8192 |
| `height` | Altura da tela SVG de saída (viewBox), em unidades do usuário. Defina tanto `width` quanto `height` para controlar o tamanho e a proporção da saída; deixe qualquer um deles em 0 para permitir que o modelo escolha, o que geralmente resulta em uma tela quadrada. Parâmetro avançado (padrão: 0). | INT | Não | 0 a 8192 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; os resultados reais são não determinísticos, independentemente da semente. Este parâmetro tem a funcionalidade "control after generate" (padrão: 42). | INT | Não | 0 a 2147483647 |

**Nota:** Insira pelo menos um assunto de ícone, caso contrário o nó gera um erro. No máximo 9 assuntos são enviados e cada assunto é limitado a 256 caracteres; qualquer linha além da nona é ignorada e um assunto com mais de 256 caracteres é rejeitado. Quando `style_ref` está definido, ele tem precedência sobre o prompt de estilo, as imagens de referência e os widgets de estilo, que não são enviados. Assuntos que falham ao desenhar são ignorados com um aviso no log; quando nenhum ícone é desenhado, o nó gera um erro.

## Saídas

| Nome de Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `SVG` | Um SVG por assunto desenhado com sucesso, na ordem em que os assuntos foram listados. | SVG |
| `style_ref` | O id de estilo salvo, quando `save_style` solicitou um e o Quiver o salvou. Alimente-o de volta em `style_ref` para adicionar assuntos no mesmo estilo. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverIconsNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `d959ae0b1126d1740e26a7b9b8ead10625314b12e4940147acf0427c978a6490`
