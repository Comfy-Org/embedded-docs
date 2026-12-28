# Viggle Video Remix

Il nodo Viggle Video Remix sostituisce la persona principale in un video con un personaggio da un'immagine, mantenendo il movimento del video, utilizzando l'API Viggle. Il costo varia in base alla durata dell'output.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagine` | Il personaggio che sostituisce la persona principale nel video. Un'immagine. | IMAGE | Sì | N/A |
| `video` | La sorgente del movimento. Viene sostituita solo la persona principale (in primo piano, al centro); le altre restano. 0.5-90 s, fino a 100 MB. | VIDEO | Sì | 0.5 a 90 secondi |
| `modello` | V4 mantiene le proporzioni e i dettagli del personaggio; V3 assottiglia il personaggio verso proporzioni umane (predefinito: `"V4"`). | COMBO | Sì | `"V3"`<br>`"V4"` |
| `sfondo` | original mantiene la scena del video; solid applica un colore uniforme dietro il personaggio. | DYNAMIC_COMBO | Sì | `"original"`<br>`"solid"` |
| `seme` | Il seed controlla se il nodo debba essere rieseguito; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input per sfondo solido

Mostrato quando `background` è impostato su `"solid"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `color` | Colore di sfondo uniforme applicato dietro il personaggio (predefinito: `"#00b140"`). | COLOR | Sì | N/A |

**Nota:** L'input immagine deve contenere esattamente un'immagine; un batch viene rifiutato. Il video viene convertito in MP4 (H.264) prima del caricamento, le dimensioni dispari vengono ritagliate a valori pari e un video superiore a 100 MB viene rifiutato.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video rimixato. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixNode/it.md)

---
**Source fingerprint (SHA-256):** `bf9b471baf486aca8ce5197470bd36af44eb0f8086b3ee98760fa99655d248b4`
