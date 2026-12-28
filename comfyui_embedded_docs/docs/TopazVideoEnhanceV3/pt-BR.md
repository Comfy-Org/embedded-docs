# Topaz Video Enhance

O nó Topaz Video Enhance faz upscale de um vídeo para FullHD ou 4K com um modelo Topaz Starlight ou Astra e pode suavizar seu movimento com interpolação de quadros. Escolha um `upscaler_model`, um `interpolation_model` ou ambos; o nó envia o vídeo para a API da Topaz e retorna o resultado aprimorado.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `video` | O vídeo de entrada a ser processado. | VIDEO | Sim | - |
| `upscaler_model` | O modelo usado para fazer upscale do vídeo. Cada opção revela seus próprios subparâmetros abaixo; selecionar `"Disabled"` desativa o upscale e deixa apenas a interpolação de quadros. | DYNAMIC_COMBO | Sim | `"Starlight 2.7"`<br>`"Starlight Fast 3"`<br>`"Astra 2"`<br>`"Disabled"` |
| `interpolation_model` | O modelo usado para interpolar quadros. Selecionar `"Disabled"` desativa a interpolação. | DYNAMIC_COMBO | Sim | `"Disabled"`<br>`"apo-8"` |

As seções abaixo listam os subparâmetros exibidos para cada opção não desativada.

### Entradas do Starlight 2.7

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `upscaler_resolution` | Resolução de saída alvo do upscale. O 4K é limitado a 2000 quadros de entrada. | COMBO | Sim | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `sharpness` | Nitidez do upscale; valores menores produzem uma aparência mais suave (padrão: 5). | INT | Sim | 1 a 5 |

### Entradas do Starlight Fast 3

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `upscaler_resolution` | Resolução de saída alvo do upscale. | COMBO | Sim | `"FullHD (1080p)"`<br>`"4K (2160p)"` |

### Entradas do Astra 2

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `upscaler_resolution` | Resolução de saída alvo do upscale. O Astra 2 é limitado a 1500 quadros de entrada. | COMBO | Sim | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `creativity` | 0 mantém fidelidade à fonte, 1 adiciona a maior quantidade de novos detalhes (padrão: 0.5). | FLOAT | Sim | 0.0 a 1.0 (passo: 0.1) |
| `prompt` | Descreva o que está no vídeo em vez de dar instruções (padrão: vazio). | STRING | Sim | Texto multilinha |
| `sharp` | Nitidez da fonte antes do upscale: 0 a desfoca, 0.5 a deixa inalterada, 1 a nitidiza (padrão: 0.5). Configuração avançada. | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |
| `realism` | Puxa o resultado em direção ao realismo fotográfico; 0 usa o padrão do modelo (padrão: 0.0). Configuração avançada. | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |

### Entradas do apo-8

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `interpolation_frame_rate` | Taxa de quadros de saída (padrão: 60). | INT | Sim | 15 a 240 |
| `interpolation_slowmo` | Fator de câmera lenta aplicado ao vídeo de entrada. Por exemplo, 2 deixa a saída duas vezes mais lenta e dobra a duração (padrão: 1). Configuração avançada. | INT | Sim | 1 a 16 |
| `interpolation_duplicate` | Analisa a entrada em busca de quadros duplicados e os remove (padrão: False). Configuração avançada. | BOOLEAN | Sim | False<br>True |
| `interpolation_duplicate_threshold` | Sensibilidade de detecção para quadros duplicados (padrão: 0.01). Configuração avançada. | FLOAT | Sim | 0.001 a 0.1 (passo: 0.001) |

**Restrições importantes:**

- Pelo menos um entre `upscaler_model` ou `interpolation_model` deve estar habilitado; se ambos estiverem como `"Disabled"`, o nó gera um erro.
- `"Starlight Fast 3"` e `"Astra 2"` não suportam vídeos HDR. Use `"Starlight 2.7"` ou conecte um vídeo SDR.
- `"Starlight 2.7"` em `"4K (2160p)"` é limitado a 2000 quadros de entrada.
- `"Astra 2"` é limitado a 1500 quadros de entrada e seu `prompt` aceita no máximo 2000 caracteres.
- `"FullHD (1080p)"` limita o lado curto da saída a 1080 pixels e o lado longo a 1920 pixels, enquanto `"4K (2160p)"` os limita a 2160 e 3840 pixels. A saída mantém a proporção da entrada, é escalada para caber nesses limites e sua largura e altura são arredondadas para números pares.
- Vários parâmetros (`sharp`, `realism`, `interpolation_slowmo`, `interpolation_duplicate`, `interpolation_duplicate_threshold`) estão marcados como avançados na interface e podem ficar ocultos por padrão.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|---------------|-----------|---------------|
| `video` | O vídeo aprimorado após a aplicação dos filtros de upscale e interpolação selecionados. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoEnhanceV3/pt-BR.md)

---
**Source fingerprint (SHA-256):** `6b426bd071edcaeced19fe66cb78807f50fd8e50a2ad61a0a6239b052557b0f2`
