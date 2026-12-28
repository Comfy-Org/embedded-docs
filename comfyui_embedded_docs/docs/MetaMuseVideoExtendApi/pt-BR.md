# Extensão de vídeo Meta Muse

Meta Muse Video Extend continua um vídeo existente guiado por um prompt de texto, usando o modelo Muse Video da Meta.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo` | Modelo a usar. | DYNAMIC_COMBO | Sim | `"muse-video-2.0"` |

Selecionar um modelo na lista mostra as configurações compatíveis com esse modelo. O único modelo disponível é `muse-video-2.0`; suas configurações estão listadas abaixo.

### Entradas do muse-video-2.0

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `video` | Vídeo a estender. Cobrado por segundo de vídeo de entrada. | VIDEO | Sim | 4 a 30 segundos |
| `prompt` | Descreve como o vídeo continua (pelo menos 1 caractere). | STRING | Sim | Texto multilinha (pelo menos 1 caractere) |
| `ratio` | Proporção do vídeo de saída. | COMBO | Sim | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Duração do vídeo adicionado em segundos (padrão: 10). | INT | Sim | 4 a 30 |
| `seed` | Semente para determinar se o nó deve ser executado novamente; a API não possui semente, portanto os resultados reais são não determinísticos independentemente deste valor (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Observação:** O vídeo de entrada deve ter 24 fps, pelo menos 4 segundos de duração, no máximo 50 MB quando codificado como MP4 e uma destas resoluções: 1280x720, 720x1280, 960x720, 720x960, 720x720 ou 1680x720. O prompt deve conter pelo menos um caractere.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `VIDEO` | O vídeo estendido com áudio. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoExtendApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `8a770cf07270fb8e00b48470ff2f516434603cf9fafd0b3cfc57071cf89c05ef`
