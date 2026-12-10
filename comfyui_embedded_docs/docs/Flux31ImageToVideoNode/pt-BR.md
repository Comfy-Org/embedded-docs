# Flux 3.1 Image to Video

O nó Flux 3.1 Image to Video anima uma imagem com FLUX 3.1: a imagem se torna o quadro inicial de um clipe que também carrega áudio sincronizado. O prompt descreve como a cena deve se mover e soar, e o nó retorna o clipe finalizado assim que estiver pronto.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `start_frame` | O quadro inicial do clipe. | IMAGE | Sim | N/A |
| `prompt` | Como a cena deve se mover e soar; o prompt é interpretado e expandido antes da geração. (padrão: "") | STRING | Sim | Até 32.768 caracteres |
| `mode` | "quality" fornece o melhor resultado, especialmente com referências; "fast" retorna mais cedo e custa menos por segundo. (padrão: "quality") | COMBO | Sim | "fast"<br>"quality" |
| `aspect_ratio` | Proporção de aspecto da saída. "auto" é escolhido a partir do prompt e de quaisquer entradas. (padrão: "auto") | COMBO | Sim | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Duração do clipe em segundos. (padrão: "5") | COMBO | Sim | "5" a "20" (segundos inteiros) |
| `resolution` | Resolução da saída. Os tamanhos são múltiplos de 32, então 720p em 16:9 é 1280x704. (padrão: "720p") | COMBO | Sim | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolerância de moderação; 0 é o mais rígido. (parâmetro avançado, padrão: 4) | INT | Sim | 0 a 4 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; o FLUX escolhe sua própria semente, então os resultados reais são não determinísticos independentemente deste valor. (padrão: 42) | INT | Sim | 0 a 4294967295 |

**Nota:** O prompt deve conter pelo menos um caractere. A imagem `start_frame` é enviada ao serviço antes do início da geração. O preço exibido é baseado em `mode`, `resolution` e `duration`.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `video` | O clipe de vídeo gerado com áudio sincronizado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `11de63f397eaa6b02e6a4afe443ccb04b29463be1c5bd33180ae6f54019573ab`
