# ByteDance Seedance 2.5 Referência para Vídeo

ByteDance Seedance 2.5 Reference to Video gera, edita ou estende vídeos usando os modelos ByteDance Seedance (Seedance 2.6, 2.5, 2.5 Draft, 2.0, 2.0 Fast e 2.0 Mini), orientado por um prompt de texto e por imagens, vídeos, áudios de referência opcionais ou ativos de biblioteca previamente enviados. O nó envia as referências, submete uma tarefa de geração, aguarda a conclusão e retorna o arquivo de vídeo finalizado. Selecionar `Seedance 2.5 Draft` renderiza uma prévia rápida em 480p; conecte o `draft_task_id` resultante ao nó ByteDance Seedance 2.5 Draft to Final Video para renderizar o final em 1080p ou 4k.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | Seletor de modelo. Seedance 2.6 para o modelo mais recente, vídeos de 720p a 4k com até 30 segundos; Seedance 2.5 para vídeos de 480p a 4k com até 30 segundos; Seedance 2.5 Draft para uma prévia rápida em 480p cujo `draft_task_id` de saída renderiza o final em 1080p ou 4k no nó ByteDance Seedance 2.5 Draft to Final Video; Seedance 2.5 Flash para vídeos de 480p e 720p com até 30 segundos; Seedance 2.0 para qualidade máxima e 4k; Fast para otimização de velocidade; Mini para a geração mais rápida e de menor custo. Selecionar um modelo altera os widgets de entrada exibidos abaixo. | DYNAMIC_COMBO | Sim | "Seedance 2.6"<br>"Seedance 2.5"<br>"Seedance 2.5 Draft"<br>"Seedance 2.5 Flash"<br>"Seedance 2.0"<br>"Seedance 2.0 Fast"<br>"Seedance 2.0 Mini" |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. Padrão: 0. | INT | Sim | 0 a 2147483647 |
| `watermark` | Se deve adicionar uma marca d'água ao vídeo. Padrão: False. Configuração avançada. | BOOLEAN | Sim | true<br>false |

### Entradas do Seedance 2.6

Estas entradas aparecem quando `model` está definido como "Seedance 2.6".

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt de texto para a geração do vídeo. Coloque as falas entre aspas duplas para orientar o diálogo gerado. Padrão: string vazia. | STRING | Sim | Texto multilinha |
| `resolution` | Resolução do vídeo de saída. Padrão: 720p. Use o valor exato em minúsculas `"4k"` para renderizar em 4k. | COMBO | Sim | "720p"<br>"1080p"<br>"4k" |
| `ratio` | Proporção de tela do vídeo de saída. Padrão: 16:9. | COMBO | Sim | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Duração do vídeo de saída em segundos (4-30). Padrão: 5. | INT | Sim | 4 a 30 |
| `generate_audio` | Ativa a geração de áudio para o vídeo de saída. Padrão: True. | BOOLEAN | Sim | true<br>false |
| `task_type` | O que fazer com a mídia de referência. Todo valor exceto auto é validado quando a tarefa é submetida, de modo que configurações incompatíveis falham antes do início da geração.<br>auto: o modelo infere a tarefa a partir do prompt e das entradas, e configurações que conflitam com essa leitura só falham após o início da geração.<br>reference: gera um novo vídeo guiado pelas imagens, vídeos e áudios de referência.<br>edit: altera um vídeo de referência conectado (adicionar, remover, substituir); a saída mantém a duração e a proporção do próprio clipe de origem, e os widgets `duration` e `ratio` são ignorados.<br>extend: continua um vídeo de referência conectado para frente ou para trás; o prompt deve dizer "extend forward", "extend backward" ou "continue", a proporção segue o clipe de origem, e a saída contém apenas o segmento recém-gerado com a duração definida, e não o clipe de origem. Padrão: auto. | COMBO | Sim | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Formato de contêiner do vídeo de saída. Padrão: mp4. | COMBO | Sim | "mp4" |

### Entradas do Seedance 2.5

Estas entradas aparecem quando `model` está definido como "Seedance 2.5".

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt de texto para a geração do vídeo. Coloque as falas entre aspas duplas para orientar o diálogo gerado. Padrão: string vazia. | STRING | Sim | Texto multilinha |
| `resolution` | Resolução do vídeo de saída. Padrão: 720p. Use o valor exato em minúsculas `"4k"` para renderizar em 4k. O modelo Seedance 2.5 Draft renderiza apenas em 480p; para obter 4k, renderize o final do draft com o nó ByteDance Seedance 2.5 Draft to Final Video e defina o `resolution` desse nó como `"4k"` (o padrão dele é `"1080p"`). Se você executar o Draft novamente, defina primeiro seu controle de seed como fixo (ou cole o `draft_task_id` do draft que você revisou nesse nó); caso contrário, a nova execução cria um novo draft e o final não corresponderá ao que você revisou. | COMBO | Sim | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Proporção de tela do vídeo de saída. Padrão: 16:9. | COMBO | Sim | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Duração do vídeo de saída em segundos (4-30). Padrão: 5. | INT | Sim | 4 a 30 |
| `generate_audio` | Ativa a geração de áudio para o vídeo de saída. Padrão: True. | BOOLEAN | Sim | true<br>false |
| `task_type` | O que fazer com a mídia de referência. Todo valor exceto auto é validado quando a tarefa é submetida, de modo que configurações incompatíveis falham antes do início da geração.<br>auto: o modelo infere a tarefa a partir do prompt e das entradas, e configurações que conflitam com essa leitura só falham após o início da geração.<br>reference: gera um novo vídeo guiado pelas imagens, vídeos e áudios de referência.<br>edit: altera um vídeo de referência conectado (adicionar, remover, substituir); a saída mantém a duração e a proporção do próprio clipe de origem, e os widgets `duration` e `ratio` são ignorados.<br>extend: continua um vídeo de referência conectado para frente ou para trás; o prompt deve dizer "extend forward", "extend backward" ou "continue", a proporção segue o clipe de origem, e a saída contém apenas o segmento recém-gerado com a duração definida, e não o clipe de origem. Padrão: auto. | COMBO | Sim | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Formato de contêiner do vídeo de saída. Padrão: mp4. | COMBO | Sim | "mp4" |

### Entradas do Seedance 2.5 Draft

Estas entradas aparecem quando `model` está definido como "Seedance 2.5 Draft". O conjunto de parâmetros corresponde ao do Seedance 2.5 acima, exceto que `resolution` oferece apenas `"480p"` (padrão `"480p"`).

### Entradas do Seedance 2.5 Flash

Estas entradas aparecem quando `model` está definido como "Seedance 2.5 Flash".

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt de texto para a geração do vídeo. Coloque as falas entre aspas duplas para orientar o diálogo gerado. Padrão: string vazia. | STRING | Sim | Texto multilinha |
| `resolution` | Resolução do vídeo de saída. (padrão: `"720p"`) | COMBO | Sim | "480p"<br>"720p" |
| `ratio` | Proporção de tela do vídeo de saída. Padrão: 16:9. | COMBO | Sim | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Duração do vídeo de saída em segundos (4-30). Padrão: 5. | INT | Sim | 4 a 30 |
| `generate_audio` | Ativa a geração de áudio para o vídeo de saída. Padrão: True. | BOOLEAN | Sim | true<br>false |
| `task_type` | O que fazer com a mídia de referência. Todo valor exceto auto é validado quando a tarefa é submetida, de modo que configurações incompatíveis falham antes do início da geração.<br>auto: o modelo infere a tarefa a partir do prompt e das entradas, e configurações que conflitam com essa leitura só falham após o início da geração.<br>reference: gera um novo vídeo guiado pelas imagens, vídeos e áudios de referência.<br>edit: altera um vídeo de referência conectado (adicionar, remover, substituir); a saída mantém a duração e a proporção do próprio clipe de origem, e os widgets `duration` e `ratio` são ignorados.<br>extend: continua um vídeo de referência conectado para frente ou para trás; o prompt deve dizer "extend forward", "extend backward" ou "continue", a proporção segue o clipe de origem, e a saída contém apenas o segmento recém-gerado com a duração definida, e não o clipe de origem. Padrão: auto. | COMBO | Sim | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Formato de contêiner do vídeo de saída. Padrão: mp4. | COMBO | Sim | "mp4" |

### Entradas do Seedance 2.0

Estas entradas aparecem quando `model` está definido como "Seedance 2.0".

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt de texto para a geração do vídeo. Padrão: string vazia. | STRING | Sim | Texto multilinha |
| `resolution` | Resolução do vídeo de saída. | COMBO | Sim | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Proporção de tela do vídeo de saída. Padrão: adaptive. | COMBO | Sim | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Duração do vídeo de saída em segundos (4-15). Padrão: 7. | INT | Sim | 4 a 15 |
| `generate_audio` | Ativa a geração de áudio para o vídeo de saída. Padrão: True. | BOOLEAN | Sim | true<br>false |

### Entradas do Seedance 2.0 Fast e do Seedance 2.0 Mini

Estas entradas aparecem quando `model` está definido como "Seedance 2.0 Fast" ou "Seedance 2.0 Mini". Ambos os modelos compartilham o mesmo conjunto de entradas.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Prompt de texto para a geração do vídeo. Padrão: string vazia. | STRING | Sim | Texto multilinha |
| `resolution` | Resolução do vídeo de saída. | COMBO | Sim | "480p"<br>"720p" |
| `ratio` | Proporção de tela do vídeo de saída. Padrão: adaptive. | COMBO | Sim | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Duração do vídeo de saída em segundos (4-15). Padrão: 7. | INT | Sim | 4 a 15 |
| `generate_audio` | Ativa a geração de áudio para o vídeo de saída. Padrão: True. | BOOLEAN | Sim | true<br>false |

### Entradas de referência

Estes espaços de referência expansíveis estão disponíveis para todos os modelos. O número máximo de espaços varia conforme o modelo: Seedance 2.6 e Seedance 2.5 suportam até 30 imagens, 10 vídeos, 10 áudios e 30 ativos; Seedance 2.5 Flash suporta até 10 imagens, 5 vídeos, 5 áudios e 10 ativos; Seedance 2.0, 2.0 Fast e 2.0 Mini suportam até 9 imagens, 3 vídeos, 3 áudios e 9 ativos. O Seedance 2.5 Draft compartilha os limites do Seedance 2.5.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `reference_images` | Espaço expansível: conecte de 1..N imagens de referência que orientam a saída. O limite de quantidade depende do modelo (consulte as seções do modelo). As imagens são validadas quanto à proporção (0.4 a 2.5) e reduzidas automaticamente para um lado máximo de 6000 pixels. | IMAGE | Não | 1..9 espaços (família Seedance 2.0)<br>1..30 espaços (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 espaços (Seedance 2.5 Flash) |
| `reference_videos` | Espaço expansível: conecte de 1..N vídeos de referência. O limite de quantidade depende do modelo (consulte as seções do modelo). Cada vídeo deve ter pelo menos 1.8 segundos de duração e deve respeitar os limites de pixels do modelo e da resolução selecionados. | VIDEO | Não | 1..3 espaços (família Seedance 2.0)<br>1..10 espaços (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 espaços (Seedance 2.5 Flash) |
| `reference_audios` | Espaço expansível: conecte de 1..N faixas de áudio de referência. O limite de quantidade depende do modelo (consulte as seções do modelo). Cada áudio deve ter pelo menos 1.8 segundos de duração. | AUDIO | Não | 1..3 espaços (família Seedance 2.0)<br>1..10 espaços (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 espaços (Seedance 2.5 Flash) |
| `reference_assets` | Espaço expansível: conecte de 1..N strings de ID de ativo para mídias já enviadas à biblioteca virtual do Seedance. Cada ativo deve estar com status Active. Você pode fazer referência a um ativo no prompt com tokens como `asset1` ou `asset 1`; o nó os substitui pelo rótulo posicional do ativo (por exemplo, "Image 2" ou "Video 1"). | STRING | Não | 1..9 espaços (família Seedance 2.0)<br>1..30 espaços (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 espaços (Seedance 2.5 Flash) |
| `auto_downscale` | Reduz automaticamente os vídeos de referência que excedem o orçamento de pixels do modelo para a resolução selecionada. A proporção é preservada; vídeos que já estão dentro dos limites não são alterados. Padrão: True. | BOOLEAN | Não | true<br>false |
| `auto_upscale` | Aumenta automaticamente os vídeos de referência que estão abaixo da contagem mínima de pixels do modelo para a resolução selecionada. A proporção é preservada; vídeos que já atendem ao mínimo não são alterados. Observação: aumentar a resolução de uma fonte de baixa resolução não adiciona detalhes reais e pode produzir gerações de qualidade inferior. Padrão: False. Configuração avançada. | BOOLEAN | Não | true<br>false |

**Nota:** É necessária pelo menos uma imagem, vídeo ou ativo de referência para executar o nó (Seedance 2.6, Seedance 2.5 e Seedance 2.5 Flash também aceitam referências somente de áudio). Vídeos e áudios de referência devem ter cada um pelo menos 1.8 segundos de duração, e a duração combinada de todos os vídeos de referência (e, separadamente, de todos os áudios de referência) não deve exceder o total máximo de segundos do modelo selecionado. As imagens de referência devem ter uma proporção entre aproximadamente 2:5 e 5:2 (0.4 a 2.5), ter pelo menos 300x300 pixels e são reduzidas automaticamente para um lado máximo de 6000 pixels. As opções "edit" e "extend" de `task_type` estão disponíveis apenas com Seedance 2.6, Seedance 2.5 e Seedance 2.5 Flash e ambas exigem pelo menos um vídeo de referência; quando "edit" é usado, a saída mantém a duração e a proporção do próprio clipe de origem e os widgets `duration` e `ratio` são ignorados; quando "extend" é usado, a saída contém apenas o segmento recém-gerado com a duração definida. Os ativos referenciados devem estar com status Active, caso contrário a tarefa falha. Toda execução retorna seu ID de tarefa como `draft_task_id`, mas apenas o ID de uma execução de `Seedance 2.5 Draft` pode ser renderizado pelo nó ByteDance Seedance 2.5 Draft to Final Video; portanto, com qualquer outro modelo, a saída deve ser deixada desconectada, caso contrário a execução falha.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `video` | O vídeo gerado, baixado do provedor assim que a tarefa de geração é concluída. Contém áudio quando a geração de áudio está ativada. | VIDEO |
| `draft_task_id` | ID de tarefa retornado pela execução. Apenas uma execução de `Seedance 2.5 Draft` produz um draft que o nó ByteDance Seedance 2.5 Draft to Final Video pode renderizar; com qualquer outro modelo, a saída deve ser deixada desconectada, caso contrário a execução falha. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2ReferenceNodeV2/pt-BR.md)

---
**Source fingerprint (SHA-256):** `0812d9bb723c984c3f81b2717023f94b7f8a9b79cf0ae5380903e4b3467416f4`
