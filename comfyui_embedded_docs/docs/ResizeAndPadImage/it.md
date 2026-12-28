# Ridimensiona e Aggiungi Bordo all'Immagine

Il nodo ResizeAndPadImage ridimensiona un'immagine per adattarla alle dimensioni specificate mantenendo le proporzioni originali. Ridimensiona l'immagine proporzionalmente verso il basso per adattarla alla larghezza e all'altezza di destinazione, quindi aggiunge padding attorno ai bordi per riempire lo spazio rimanente. Il colore del padding e il metodo di interpolazione possono essere personalizzati per controllare l'aspetto delle aree di padding e la qualità del ridimensionamento.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `immagine` | L'immagine di input da ridimensionare e a cui aggiungere padding | IMAGE | Sì | - |
| `larghezza_obiettivo` | La larghezza desiderata dell'immagine di output (predefinito: 512) | INT | Sì | da 1 a MAX_RESOLUTION |
| `altezza_obiettivo` | L'altezza desiderata dell'immagine di output (predefinito: 512) | INT | Sì | da 1 a MAX_RESOLUTION |
| `colore_bordo` | Il colore da usare per le aree di padding attorno all'immagine ridimensionata (predefinito: "white") | COMBO | Sì | "white"<br>"black" |
| `interpolazione` | Il metodo di interpolazione usato per ridimensionare l'immagine (predefinito: "area") | COMBO | Sì | "area"<br>"bicubic"<br>"nearest-exact"<br>"bilinear"<br>"lanczos"<br>"ravu" |

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `image` | L'immagine di output ridimensionata e con padding | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeAndPadImage/it.md)

---
**Source fingerprint (SHA-256):** `527a7260282f5233478e00fb33812c5a179d46f69db5e3c8546b8c2551dac176`
