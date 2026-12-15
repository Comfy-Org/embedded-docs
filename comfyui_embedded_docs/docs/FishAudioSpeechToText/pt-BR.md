# Fish Audio Fala para Texto

Este nó transcreve áudio em texto usando o serviço de conversão de fala em texto da Fish Audio. Ele detecta automaticamente o idioma do áudio e, opcionalmente, pode retornar segmentos com timestamps no nível de palavra como JSON.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `audio` | Áudio a ser transcrito. | AUDIO | Sim | — |
| `language` | Dica de idioma ISO 639-1 (ex. 'en', 'zh'). O idioma é detectado automaticamente de qualquer forma. Padrão: "" (string vazia). | STRING | Não | Qualquer código de idioma ISO 639-1, ex. `en`, `zh`; string vazia para detecção automática |
| `precise_timestamps` | Retorna segmentos com timestamps no nível de palavra. Padrão: false. | BOOLEAN | Não | true ou false |
| `model` | Modelo a usar para conversão de fala em texto. (padrão: "transcribe-2-pro") | COMBO | Não | `"transcribe-2-pro"`<br>`"transcribe-1-pro"` |

Observação: o parâmetro `language` é apenas uma dica — o idioma é sempre detectado automaticamente a partir do áudio. Quando `precise_timestamps` é false (o padrão), timestamps no nível de palavra não são retornados; quando é true, os segmentos de saída incluem timestamps no nível de palavra. O widget `model` usa `"transcribe-2-pro"` por padrão; se um prompt de API omitir `model`, será usado `"transcribe-1-pro"`.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `text` | O texto transcrito. | STRING |
| `language_code` | O código de idioma ISO 639-1 detectado para o áudio. | STRING |
| `segments_json` | String JSON contendo os segmentos da transcrição. Inclui timestamps no nível de palavra quando `precise_timestamps` está habilitado. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioSpeechToText/pt-BR.md)

---
**Source fingerprint (SHA-256):** `669372ff29eff2f1a5237c8d9d77aa68fc46bd8abb81ca74c5d83ae42d6da52d`
