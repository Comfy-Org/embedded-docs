# Ampliação de Vídeo Flux (Legado)

Flux Video Upscale amplia um clipe de vídeo de 1.5 a 3 vezes usando super-resolução FLUX. No modo criativo, ele restaura e inventa detalhes finos; no modo preciso, ele nitidiza a origem sem alterá-la.

**Nota:** Este nó está marcado como obsoleto no código-fonte.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `video` | Clipe de origem de até 60 segundos com proporção de aspecto entre 1:4 e 4:1; clipes de até 61 segundos são cortados para 60. A saída mantém a taxa de quadros da origem até 30 fps (60 fps se torna 30 fps) e é limitada a cerca de 14.4 megapixels por quadro. | VIDEO | Sim | Até 60 segundos de duração; proporção de aspecto entre 1:4 e 4:1 |
| `upscale_factor` | Tamanho da saída em relação à origem. Fontes muito grandes são ampliadas menos do que o fator solicitado por causa do limite por quadro. (padrão: 2.0) | FLOAT | Sim | 1.5 a 3.0 (passo 0.1) |
| `mode` | 'creative' restaura e inventa detalhes finos, melhor para filmagens geradas, texturas e cenários. 'precise' nitidiza a origem sem alterá-la, para rostos, produtos e filmagens reais. (padrão: "creative") | COMBO | Sim | "creative"<br>"precise" |
| `prompt` | Descrição opcional do clipe em frases completas que orienta o detalhe aprimorado; o modo criativo ignora frases com três palavras ou menos. Deixe vazio para uma ampliação neutra. (padrão: vazio) | STRING | Sim | Texto multilinha |
| `auto_downscale` | Reduz automaticamente a escala de fontes maiores que 2560x1440 pixels em área para se ajustarem ao limite de entrada. A proporção de aspecto é preservada; vídeos menores não são alterados. (padrão: true) | BOOLEAN | Sim | true<br>false |
| `safety_tolerance` | Tolerância de moderação, 0 é o mais rigoroso. (padrão: 2, parâmetro avançado) | INT | Sim | 0 a 4 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; o FLUX escolhe sua própria semente, portanto os resultados reais são não determinísticos independentemente deste valor. (padrão: 42) | INT | Sim | 0 a 4294967295 |

Nota: O vídeo de origem deve ter até 60 segundos de duração com proporção de aspecto entre 1:4 e 4:1. Se `auto_downscale` estiver desativado e a área do vídeo exceder 2560x1440 pixels, o nó gera um erro. A saída mantém a taxa de quadros da origem até 30 fps (60 fps se torna 30 fps) e é limitada a cerca de 14.4 megapixels por quadro, portanto fontes muito grandes podem ser ampliadas menos do que o fator solicitado. Cada lado da saída deve ter pelo menos 130 pixels de comprimento.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `video` | O clipe de vídeo ampliado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `55e3e816b3524cfebe21eca86c13de94af5a2f0566fd2b0369cb65351e1cf426`
