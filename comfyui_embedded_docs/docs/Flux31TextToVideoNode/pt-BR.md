# Flux 3.1 Text to Video

O nó Flux 3.1 Text to Video gera um vídeo com áudio sincronizado a partir de um prompt de texto com o FLUX 3.1. O prompt é interpretado e expandido pelo serviço antes da geração, e o nó retorna o clipe finalizado assim que ele estiver pronto.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | O que você deseja, em linguagem natural; o prompt é interpretado e expandido antes da geração. Descreva som ambiente, música e fala separadamente para áudio em camadas. (padrão: "") | STRING | Sim | Até 32,768 caracteres |
| `mode` | "quality" fornece o melhor resultado, especialmente com referências; "fast" retorna mais cedo e custa menos por segundo. (padrão: "quality") | COMBO | Sim | "fast"<br>"quality" |
| `aspect_ratio` | Proporção de aspecto da saída. "auto" é escolhido a partir do prompt e de quaisquer entradas. (padrão: "auto") | COMBO | Sim | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Duração do clipe em segundos. (padrão: "5") | COMBO | Sim | "5" a "20" (segundos inteiros) |
| `resolution` | Resolução de saída. Os tamanhos são múltiplos de 32, então 720p em 16:9 é 1280x704. (padrão: "720p") | COMBO | Sim | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolerância de moderação; 0 é o mais restritivo. (parâmetro avançado, padrão: 4) | INT | Sim | 0 a 4 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; o FLUX escolhe sua própria semente, portanto os resultados reais são não determinísticos independentemente deste valor. (padrão: 42) | INT | Sim | 0 a 4294967295 |

**Nota:** O prompt deve conter pelo menos um caractere. Em comparação com os nós de vídeo do FLUX 3, o modelo 3.1 adiciona a proporção de aspecto vertical "9:21". O preço exibido é baseado em `mode`, `resolution` e `duration`.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O clipe de vídeo gerado com áudio sincronizado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31TextToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `d6295fe89deeb5a309edb22833099e10471e874ff7973d5ca0d7aed942186035`
