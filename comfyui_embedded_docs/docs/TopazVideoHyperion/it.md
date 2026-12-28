# Topaz Hyperion Video HDR & Bit Depth

Il nodo Topaz Hyperion Video HDR & Bit Depth converte un video SDR in HDR a 10 bit, oppure un video a 8 bit in 10 bit, con Topaz Hyperion. Risoluzione e frame rate rimangono invariati.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Il video di input da convertire. Fino a 9000 fotogrammi. | VIDEO | Sì | - |
| `model` | La modalità di conversione Hyperion. `"Hyperion 3 HDR"` converte un video SDR in HDR a 10 bit (PQ, BT.2020); `"Hyperion 3 Bit-Depth"` converte un video a 8 bit in 10 bit e lo mantiene SDR. | DYNAMIC_COMBO | Sì | `"Hyperion 3 HDR"`<br>`"Hyperion 3 Bit-Depth"` |

### Input di Hyperion 3 Bit-Depth

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `banding_removal` | Intensità della rimozione del banding (predefinito: 0.5). | FLOAT | Sì | 0.0 a 1.0 (passo: 0.01) |
| `noise_removal` | Intensità della rimozione del rumore (predefinito: 0.0). | FLOAT | Sì | 0.0 a 1.0 (passo: 0.01) |
| `compression_removal` | Intensità della rimozione degli artefatti di compressione (predefinito: 0.5). | FLOAT | Sì | 0.0 a 1.0 (passo: 0.01) |

**Vincoli importanti:**

- `"Hyperion 3 HDR"` richiede un input SDR: un video HDR o HDR PQ genera un errore. Richiede inoltre almeno 10 fotogrammi.
- Il video di input può contenere al massimo 9000 fotogrammi.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video convertito. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoHyperion/it.md)

---
**Source fingerprint (SHA-256):** `463929747a4821c1f120181949abba798d03c9fdffeb2c3b5b310f9831a7dd29`
