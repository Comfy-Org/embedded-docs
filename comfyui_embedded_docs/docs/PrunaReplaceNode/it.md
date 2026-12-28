# Pruna P-Video-2 Pro Replace

Sostituisci una o due persone in un video con le persone delle tue foto utilizzando Pruna P-Video-2 Pro Replace. Il movimento, la camera e l'audio del video vengono mantenuti e l'output viene renderizzato a 24 fps.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `video` | Video di origine, della durata da 1 a 120 secondi, con rapporto d'aspetto da 1:4 a 4:1. | VIDEO | Sì | 1 a 120 secondi; rapporto d'aspetto da 1:4 a 4:1 |
| `images` | Una foto per ogni nuova persona. Due foto servono per due persone: senza prompt sostituiscono le persone da sinistra a destra e, se il video mostra una sola persona, ne viene aggiunta una seconda. | AUTOGROW | Sì | 1 a 2 immagini |
| `prompt` | Facoltativo: chi diventa chi. Se il video contiene più persone o tagli, indica chi sostituire in ogni inquadratura, ad esempio "In ogni inquadratura, sostituisci solo la giovane donna con la donna dell'immagine 1. Mantieni invariato l'uomo anziano." (predefinito: vuoto) Fino a 5000 caratteri. | STRING | Sì | Fino a 5000 caratteri |
| `resolution` | Risoluzione di output (predefinito: `"768p"`). | COMBO | Sì | `"480p"`<br>`"768p"`<br>`"1080p"`<br>`"2k"`<br>`"4k"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647<br>Passo: 1 |

**Note:**

- Collegare almeno una foto della nuova persona; il nodo genera un errore se non è collegata alcuna foto.
- Il video di origine deve durare da 1 a 120 secondi e avere un rapporto d'aspetto da 1:4 a 4:1. Il prompt accetta al massimo 5000 caratteri.
- Se il video di origine ha una traccia audio, questa viene mantenuta nell'output.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `video` | Il video con le persone sostituite. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaReplaceNode/it.md)

---
**Source fingerprint (SHA-256):** `fdc507c234137b3894d21dc7eef80319604985011ad71d0f8abaddae513fab08`
