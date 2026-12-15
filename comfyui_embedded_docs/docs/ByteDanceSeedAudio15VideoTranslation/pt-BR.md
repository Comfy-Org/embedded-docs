# ByteDance Seed Audio 1.5 Video Translation

Traduza a fala de um vídeo para outro idioma com o ByteDance Seed Audio 1.5, mantendo as vozes dos falantes, a música de fundo e os efeitos sonoros. O nó retorna o vídeo dublado, sua nova trilha sonora e legendas no idioma de destino e no idioma original.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Range |
|-----------|-------------|-----------|----------|-------|
| `video` | Vídeo a ser dublado, de 4 segundos a 6 minutos, com fala audível. Vídeos maiores que 1920x1080 são reduzidos, e o vídeo de saída mantém esse tamanho. | VIDEO | Sim | 4 segundos a 6 minutos |
| `target_language` | Idioma para o qual a fala será dublada. (padrão: `"English"`) | COMBO | Sim | 30 idiomas |
| `translation` | Como a tradução é produzida: `"auto"` para tradução automática, `"glossary"` para forçar traduções fixas, ou `"custom subtitles"` para fornecer as falas você mesmo. | DYNAMIC_COMBO | Sim | `"auto"`<br>`"glossary"`<br>`"custom subtitles"` |
| `dialogue_enhancement` | Aumenta o volume da voz dublada em relação à música de fundo. (padrão: `"off"`) | COMBO | Sim | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de "glossary"

Estas entradas aparecem quando `translation` está definido como `"glossary"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Range |
|-----------|-------------|-----------|----------|-------|
| `glossary` | Traduções fixas, uma por linha no formato `source = target`, até 20 linhas. (padrão: `ComfyUI = ComfyUI`) | STRING | Sim | Até 20 linhas |

### Entradas de "custom subtitles"

Estas entradas aparecem quando `translation` está definido como `"custom subtitles"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Range |
|-----------|-------------|-----------|----------|-------|
| `subtitles` | Legendas SRT no idioma de destino, faladas palavra por palavra em vez de uma tradução automática. Cada entrada pode ter até 15 segundos. | STRING | Sim | Legendas SRT, entradas de até 15 segundos |

**Restrições:**

* O vídeo deve ter entre 4 segundos e 6 minutos, conter fala audível e ter 1920x1080 ou menos na prática: vídeos maiores são reduzidos antes do envio e o resultado mantém esse tamanho menor.
* Cada linha do glossário deve estar no formato `source = target`; linhas sem um termo de origem ou de destino geram erro, e mais de 20 linhas são rejeitadas.
* As legendas personalizadas devem ser texto SRT não vazio, e cada entrada pode ter até 15 segundos.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo dublado, com as vozes dos falantes traduzidas e os lábios mantidos em sincronia. | VIDEO |
| `AUDIO` | A nova trilha sonora separadamente, incluindo a música de fundo e os efeitos. | AUDIO |
| `subtitles` | Legendas da dublagem, no idioma de destino. | STRING |
| `source_subtitles` | Legendas da fala original. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoTranslation/pt-BR.md)

---
**Source fingerprint (SHA-256):** `81084363fcb31e3509d5071a409901df974cc07ea21457b827dc6fd1c32b9322`
