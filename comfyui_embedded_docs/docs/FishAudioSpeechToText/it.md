# Da parlato a testo Fish Audio

Questo nodo trascrive l'audio in testo usando il servizio di trascrizione vocale Fish Audio. Rileva automaticamente la lingua dell'audio e può facoltativamente restituire segmenti con timestamp a livello di parola in formato JSON.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `audio` | Audio da trascrivere. | AUDIO | Sì | — |
| `lingua` | Suggerimento della lingua ISO 639-1 (ad es. 'en', 'zh'). La lingua viene comunque rilevata automaticamente. Predefinito: "" (stringa vuota). | STRING | No | Qualsiasi codice lingua ISO 639-1, ad es. `en`, `zh`; stringa vuota per il rilevamento automatico |
| `precise_timestamps` | Restituisce segmenti con timestamp a livello di parola. Predefinito: false. | BOOLEAN | No | true o false |
| `model` | Modello da utilizzare per la trascrizione vocale. (predefinito: "transcribe-2-pro") | COMBO | No | `"transcribe-2-pro"`<br>`"transcribe-1-pro"` |

Nota: il parametro `language` è solo un suggerimento — la lingua viene sempre rilevata automaticamente dall'audio. Quando `precise_timestamps` è false (il valore predefinito), i timestamp a livello di parola non vengono restituiti; quando è true, i segmenti di output includono timestamp a livello di parola. Il widget `model` usa `"transcribe-2-pro"` per impostazione predefinita; se un prompt API omette `model`, viene usato `"transcribe-1-pro"`.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `text` | Il testo trascritto. | STRING |
| `language_code` | Il codice lingua ISO 639-1 rilevato per l'audio. | STRING |
| `segments_json` | Stringa JSON contenente i segmenti della trascrizione. Include timestamp a livello di parola quando `precise_timestamps` è abilitato. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioSpeechToText/it.md)

---
**Source fingerprint (SHA-256):** `669372ff29eff2f1a5237c8d9d77aa68fc46bd8abb81ca74c5d83ae42d6da52d`
