# PixVerse V7 Image to Video

Anima un'immagine trasformandola in un video fino a 60 secondi con PixVerse V7, opzionalmente con audio nativo. L'output mantiene il rapporto d'aspetto dell'immagine di input. Scegli le impostazioni di qualità, durata e audio; il nodo attende che PixVerse termini e restituisce il video finito.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | Immagine da animare. Il suo rapporto d'aspetto viene mantenuto nell'output. | IMAGE | Sì | - |
| `model` | Modello e impostazioni di generazione. | DYNAMIC_COMBO | Sì | `"PixVerse V7"` |

### Input di PixVerse V7

Questi input vengono visualizzati quando `model` è impostato su `"PixVerse V7"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt facoltativo che descrive il movimento da aggiungere all'immagine. Predefinito: stringa vuota. | STRING | Sì | 0 a 20000 caratteri |
| `quality` | Risoluzione di output. Le dimensioni esatte del frame dipendono dal rapporto d'aspetto, ad es. 480p è 854x480 a 16:9 e 640x640 a 1:1. Predefinito: `"720p"`. | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Durata del video generato in secondi. Predefinito: 5. | INT | Sì | 3 a 60 |
| `generate_audio` | Genera una traccia audio nativa insieme al video. Predefinito: True. | BOOLEAN | Sì | True<br>False |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* L'immagine di input deve avere un rapporto d'aspetto compreso tra 1:4 e 4:1.
* Il `prompt` è limitato a 20000 caratteri e può essere lasciato vuoto.
* Il nodo attende che PixVerse termini la generazione del video e poi lo scarica. La richiesta fallisce con un errore quando PixVerse ha già raggiunto il numero massimo di generazioni simultanee, l'account del provider è senza crediti o la moderazione dei contenuti rifiuta la richiesta.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video generato. Include una traccia audio nativa quando `generate_audio` è abilitato. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ImageToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `52ee7152bf644af717a892a6264740ec4737b8ae06f31b8832b6f63cdb1a166f`
