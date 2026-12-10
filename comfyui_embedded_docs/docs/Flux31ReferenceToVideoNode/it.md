# Flux 3.1 Reference to Video

Il nodo Flux 3.1 Reference to Video genera un video con audio sincronizzato da 1 a 8 riferimenti con FLUX 3.1. Le immagini veicolano soggetti e ambientazioni, una clip presta il proprio movimento o viene modificata sul posto, e l'audio diventa la colonna sonora o la voce. I riferimenti sono indirizzati nel prompt come `@Image1`, `@Video1` e `@Audio1`, numerati per tipo nell'ordine di connessione.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `images` | Immagini di riferimento, a cui fare riferimento nel prompt come `@Image1`, `@Image2` e così via. Un input in batch conta una volta per ogni immagine. | IMAGE | No | 0 a 8 immagini |
| `videos` | Clip di riferimento, a cui fare riferimento come `@Video1`, `@Video2` e così via. Vengono usati solo i primi 20 secondi di ogni clip. | VIDEO | No | 0 a 8 clip |
| `audios` | Audio di riferimento, a cui fare riferimento come `@Audio1`, `@Audio2` e così via. Ogni clip può durare fino a 60 secondi. | AUDIO | No | 0 a 8 clip |
| `prompt` | Cosa deve mostrare e come deve suonare la clip, e a cosa serve ogni riferimento; fai riferimento a essi come `@Image1`, `@Video1` e `@Audio1`. Per modificare una clip, collegala come video e indica cosa cambia e cosa rimane. (predefinito: "") | STRING | Sì | Fino a 32.768 caratteri |
| `mode` | "quality" offre il miglior risultato, soprattutto con i riferimenti; "fast" restituisce prima e costa meno al secondo. (predefinito: "quality") | COMBO | Sì | "fast"<br>"quality" |
| `aspect_ratio` | Proporzioni dell'output. "auto" viene scelto dal prompt e da eventuali input. (predefinito: "auto") | COMBO | Sì | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Durata della clip in secondi. (predefinito: "5") | COMBO | Sì | da "5" a "20" (secondi interi) |
| `resolution` | Risoluzione dell'output. Le dimensioni sono multipli di 32, quindi 720p a 16:9 è 1280x704. (predefinito: "720p") | COMBO | Sì | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolleranza di moderazione; 0 è il valore più restrittivo. (parametro avanzato, predefinito: 4) | INT | Sì | 0 a 4 |
| `seed` | Seed per determinare se il nodo deve rieseguire; FLUX sceglie il proprio seed, quindi i risultati effettivi sono non deterministici indipendentemente da questo valore. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

**Vincoli:**

- Collega da 1 a 8 riferimenti in totale tra `images`, `videos` e `audios`. Il nodo conta separatamente ogni immagine di un batch.
- Un tag di riferimento nel prompt deve corrispondere a un input collegato. Ad esempio, `@Image2` fallisce quando è collegata una sola immagine, e `@Audio1` fallisce quando non è collegato alcun audio.
- Il prompt deve contenere almeno un carattere.
- Il prezzo visualizzato si basa su `mode`, `resolution` e `duration`.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `video` | La clip video generata con audio sincronizzato. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ReferenceToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `721c927a89515b9796d7660f0036376e969daa72cec91941574378014bac0440`
