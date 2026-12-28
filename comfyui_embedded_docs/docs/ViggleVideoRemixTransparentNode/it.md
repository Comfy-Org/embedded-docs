# Viggle Video Remix (Trasparente)

Il nodo Viggle Video Remix (Transparent) sostituisce la persona principale in un video con un personaggio proveniente da un'immagine usando Viggle e restituisce i frame più una maschera del personaggio. Usa Join Image with Alpha e Save WEBM per scrivere un video trasparente: scegli il codec vp9 (av1 scarta il canale alfa) e imposta fps a 25 (il valore predefinito è 24). Il costo cresce con la durata dell'output.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagine` | Il personaggio che sostituisce la persona principale nel video. Un'immagine. | IMAGE | Sì | N/D |
| `video` | La sorgente del movimento. Viene sostituita solo la persona principale (in primo piano, al centro); le altre restano. 0.5-60 s, fino a 100 MB. | VIDEO | Sì | 0.5 a 60 secondi |
| `modello` | V4 mantiene le proporzioni e i dettagli del personaggio; V3 assottiglia il personaggio verso proporzioni umane (predefinito: `"V4"`). | COMBO | Sì | `"V3"`<br>`"V4"` |
| `seme` | Il seed controlla se il nodo debba essere rieseguito; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** L'input `image` deve contenere esattamente un'immagine; una batch viene rifiutata. Il video viene convertito in MP4 (H.264) prima del caricamento, le dimensioni dispari vengono ritagliate a dimensioni pari e un video superiore a 100 MB viene rifiutato.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `immagini` | Frame a 25 fps. Imposta fps in Save WEBM a 25; il valore predefinito è 24. | IMAGE |
| `mask` | 1 dove si trova lo sfondo. Usa Join Image with Alpha e Save WEBM (solo codec vp9) per un video trasparente; aggiungi Invert Mask prima di Image Composite Masked. | MASK |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixTransparentNode/it.md)

---
**Source fingerprint (SHA-256):** `cb2985704f258f2f755abc152d230da166720a155ea2d8e85704b5da55190b05`
