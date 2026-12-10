# Flux 3.1 Reference to Video

O nó Flux 3.1 Reference to Video gera um vídeo com áudio sincronizado a partir de 1 a 8 referências com FLUX 3.1. Imagens trazem sujeitos e ambientes, um clipe empresta seu movimento ou é editado no local, e o áudio se torna a trilha sonora ou a voz. As referências são referenciadas no prompt como `@Image1`, `@Video1` e `@Audio1`, numeradas por tipo na ordem de conexão.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `images` | Imagens de referência, referenciadas no prompt como `@Image1`, `@Image2` e assim por diante. Uma entrada em lote conta uma vez por imagem. | IMAGE | Não | 0 a 8 imagens |
| `videos` | Clipes de referência, referenciados como `@Video1`, `@Video2` e assim por diante. Apenas os primeiros 20 segundos de cada clipe são usados. | VIDEO | Não | 0 a 8 clipes |
| `audios` | Áudio de referência, referenciado como `@Audio1`, `@Audio2` e assim por diante. Cada clipe pode ter até 60 segundos de duração. | AUDIO | Não | 0 a 8 clipes |
| `prompt` | O que o clipe deve mostrar e como deve soar, e para que serve cada referência; refira-se a elas como `@Image1`, `@Video1` e `@Audio1`. Para editar um clipe, conecte-o como um vídeo e diga o que muda e o que permanece. (padrão: "") | STRING | Sim | Até 32.768 caracteres |
| `mode` | "quality" fornece o melhor resultado, especialmente com referências; "fast" retorna mais rápido e custa menos por segundo. (padrão: "quality") | COMBO | Sim | "fast"<br>"quality" |
| `aspect_ratio` | Proporção de aspecto da saída. "auto" é escolhido com base no prompt e em quaisquer entradas. (padrão: "auto") | COMBO | Sim | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Duração do clipe em segundos. (padrão: "5") | COMBO | Sim | de "5" a "20" (segundos inteiros) |
| `resolution` | Resolução da saída. Os tamanhos são múltiplos de 32, então 720p em 16:9 é 1280x704. (padrão: "720p") | COMBO | Sim | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolerância de moderação; 0 é o mais rigoroso. (parâmetro avançado, padrão: 4) | INT | Sim | 0 a 4 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; o FLUX escolhe sua própria semente, então os resultados reais são não determinísticos independentemente deste valor. (padrão: 42) | INT | Sim | 0 a 4294967295 |

**Restrições:**

- Conecte de 1 a 8 referências no total entre `images`, `videos` e `audios`. O nó conta cada imagem de um lote separadamente.
- Uma tag de referência no prompt deve corresponder a uma entrada conectada. Por exemplo, `@Image2` falha quando apenas uma imagem está conectada, e `@Audio1` falha quando nenhum áudio está conectado.
- O prompt deve conter pelo menos um caractere.
- O preço exibido é baseado em `mode`, `resolution` e `duration`.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O clipe de vídeo gerado com áudio sincronizado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ReferenceToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `721c927a89515b9796d7660f0036376e969daa72cec91941574378014bac0440`
