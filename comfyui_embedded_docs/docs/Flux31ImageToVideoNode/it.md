# Flux 3.1 Image to Video

Il nodo Flux 3.1 Image to Video anima un'immagine con FLUX 3.1: l'immagine diventa il fotogramma iniziale di una clip che include anche audio sincronizzato. Il prompt descrive come la scena deve muoversi e suonare, e il nodo restituisce la clip completata quando è pronta.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `start_frame` | Il fotogramma iniziale della clip. | IMAGE | Sì | N/A |
| `prompt` | Come la scena deve muoversi e suonare; il prompt viene interpretato ed espanso prima della generazione. (predefinito: "") | STRING | Sì | Fino a 32,768 caratteri |
| `mode` | "quality" offre il risultato migliore, soprattutto con i riferimenti; "fast" restituisce prima e costa meno al secondo. (predefinito: "quality") | COMBO | Sì | "fast"<br>"quality" |
| `aspect_ratio` | Proporzioni di output. "auto" viene scelto dal prompt e dagli eventuali input. (predefinito: "auto") | COMBO | Sì | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Durata della clip in secondi. (predefinito: "5") | COMBO | Sì | Da "5" a "20" (secondi interi) |
| `resolution` | Risoluzione di output. Le dimensioni sono multipli di 32, quindi 720p in 16:9 è 1280x704. (predefinito: "720p") | COMBO | Sì | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolleranza di moderazione, 0 è il valore più severo. (parametro avanzato, predefinito: 4) | INT | Sì | 0 a 4 |
| `seed` | Seed per determinare se il nodo deve essere rieseguito; FLUX sceglie il proprio seed, quindi i risultati effettivi sono non deterministici indipendentemente da questo valore. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

**Nota:** Il prompt deve contenere almeno un carattere. L'immagine `start_frame` viene caricata nel servizio prima dell'avvio della generazione. Il prezzo visualizzato si basa su `mode`, `resolution` e `duration`.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | La clip video generata con audio sincronizzato. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `11de63f397eaa6b02e6a4afe443ccb04b29463be1c5bd33180ae6f54019573ab`
