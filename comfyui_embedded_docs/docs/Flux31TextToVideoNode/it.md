# Flux 3.1 Text to Video

Il nodo Flux 3.1 Text to Video genera un video con audio sincronizzato da un prompt testuale con FLUX 3.1. Il prompt viene interpretato ed espanso dal servizio prima della generazione, e il nodo restituisce la clip finita quando è pronta.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Ciò che desideri, in linguaggio naturale; il prompt viene interpretato ed espanso prima della generazione. Descrivi separatamente suoni ambientali, musica e parlato per un audio a più livelli. (predefinito: "") | STRING | Sì | Fino a 32,768 caratteri |
| `mode` | "quality" dà il risultato migliore, soprattutto con i riferimenti; "fast" restituisce prima e costa meno al secondo. (predefinito: "quality") | COMBO | Sì | "fast"<br>"quality" |
| `aspect_ratio` | Rapporto d'aspetto dell'output. "auto" viene scelto dal prompt e da eventuali input. (predefinito: "auto") | COMBO | Sì | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Durata della clip in secondi. (predefinito: "5") | COMBO | Sì | "5" fino a "20" (secondi interi) |
| `resolution` | Risoluzione dell'output. Le dimensioni sono multipli di 32, quindi 720p a 16:9 è 1280x704. (predefinito: "720p") | COMBO | Sì | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolleranza di moderazione; 0 è il livello più severo. (parametro avanzato, predefinito: 4) | INT | Sì | 0 a 4 |
| `seed` | Seed per determinare se il nodo deve essere rieseguito; FLUX sceglie il proprio seed, quindi i risultati effettivi sono non deterministici indipendentemente da questo valore. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

**Nota:** Il prompt deve contenere almeno un carattere. Rispetto ai nodi video FLUX 3, il modello 3.1 aggiunge il rapporto d'aspetto verticale "9:21". Il prezzo visualizzato si basa su `mode`, `resolution` e `duration`.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `video` | La clip video generata con audio sincronizzato. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31TextToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `d6295fe89deeb5a309edb22833099e10471e874ff7973d5ca0d7aed942186035`
