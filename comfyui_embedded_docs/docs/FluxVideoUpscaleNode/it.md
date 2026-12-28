# Upscaling video Flux (legacy)

Flux Video Upscale ingrandisce una clip video da 1,5 a 3 volte utilizzando la super-risoluzione FLUX. In modalità creative ripristina e inventa dettagli fini; in modalità precise nitidizza la sorgente senza modificarla.

**Nota:** Questo nodo è contrassegnato come deprecato nel codice sorgente.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Clip sorgente fino a 60 secondi con un rapporto d'aspetto tra 1:4 e 4:1; le clip fino a 61 secondi vengono tagliate a 60. L'output mantiene la frequenza fotogrammi sorgente fino a 30 fps (60 fps diventa 30 fps) ed è limitato a circa 14,4 megapixel per fotogramma. | VIDEO | Sì | Fino a 60 secondi di durata; rapporto d'aspetto tra 1:4 e 4:1 |
| `upscale_factor` | Dimensione dell'output relativa alla sorgente. Le sorgenti molto grandi vengono ingrandite meno del fattore richiesto a causa del limite per fotogramma. (predefinito: 2.0) | FLOAT | Sì | 1.5 a 3.0 (passo 0.1) |
| `modalità` | 'creative' ripristina e inventa dettagli fini, ideale per filmati generati, texture e paesaggi. 'precise' nitidizza la sorgente senza modificarla, per volti, prodotti e filmati reali. (predefinito: "creative") | COMBO | Sì | "creative"<br>"precise" |
| `prompt` | Descrizione facoltativa della clip in frasi complete che guida il dettaglio migliorato; la modalità creative ignora le frasi di tre parole o meno. Lasciare vuoto per un upscale neutro. (predefinito: vuoto) | STRING | Sì | Testo multiriga |
| `auto_downscale` | Ridimensiona automaticamente verso il basso le sorgenti più grandi di 2560x1440 pixel in area per rientrare nel limite di input. Il rapporto d'aspetto viene preservato; i video più piccoli non vengono modificati. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `tolleranza di sicurezza` | Tolleranza di moderazione, 0 è la più rigorosa. (predefinito: 2, parametro avanzato) | INT | Sì | 0 a 4 |
| `seme` | Seed per determinare se il nodo deve essere rieseguito; FLUX sceglie il proprio seed, quindi i risultati effettivi sono non deterministici indipendentemente da questo valore. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

Nota: il video sorgente deve essere lungo fino a 60 secondi con un rapporto d'aspetto tra 1:4 e 4:1. Se `auto_downscale` è disabilitato e l'area del video supera 2560x1440 pixel, il nodo genera un errore. L'output mantiene la frequenza fotogrammi sorgente fino a 30 fps (60 fps diventa 30 fps) ed è limitato a circa 14,4 megapixel per fotogramma, quindi sorgenti molto grandi potrebbero essere ingrandite meno del fattore richiesto. Ogni lato dell'output deve essere lungo almeno 130 pixel.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | La clip video ingrandita. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNode/it.md)

---
**Source fingerprint (SHA-256):** `55e3e816b3524cfebe21eca86c13de94af5a2f0566fd2b0369cb65351e1cf426`
