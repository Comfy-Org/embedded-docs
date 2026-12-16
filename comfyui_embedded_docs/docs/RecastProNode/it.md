# Recast Pro

Sostituisce una o due persone o animali in un video con quelli presenti nelle tue foto, mantenendo il movimento, la camera, i tagli e l'audio del video. Collega la clip sorgente e da 1 a 10 foto di riferimento; un prompt facoltativo indica chi diventa chi.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `video` | Video sorgente, della durata da 5 a 45 secondi, di almeno 256x256. | VIDEO | Sì | 5 a 45 secondi |
| `reference_images` | Da 1 a 10 foto della nuova persona o animale, oppure dei due nuovi soggetti, di almeno 256x256 con un rapporto d'aspetto da 0.4 a 2.5. Senza un prompt, tutte le foto devono mostrare lo stesso soggetto. | AUTOGROW | Sì | 1 a 10 immagini |
| `prompt` | Facoltativo: chi diventa chi. Riferisciti alle foto come @Image1, @Image2, ..., ad esempio "Sostituisci l'uomo a sinistra con @Image1, e la donna con @Image2". Assegna un nome a tutte le foto o a nessuna. Al massimo due persone o animali. Predefinito: stringa vuota. | STRING | Sì | 0 a 20000 caratteri |
| `keep_original_outfit` | Attivo: le nuove persone mantengono sempre gli abiti delle persone che sostituiscono. Disattivo: li mantengono comunque, a meno che il prompt non richieda l'abbigliamento mostrato nelle foto. Predefinito: False. | BOOLEAN | Sì | True<br>False |
| `resolution` | Risoluzione di output. Predefinito: `"720p"`. | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* Il video sorgente deve durare da 5 a 45 secondi ed essere di almeno 256x256 pixel.
* Ogni foto di riferimento deve essere di almeno 256x256 pixel, con un rapporto d'aspetto compreso tra 0.4 e 2.5.
* Quando il prompt assegna un nome a una foto, è necessario assegnare un nome a tutte le foto collegate; un nome che superi il numero di foto collegate genera un errore. Assegnare un nome a tutte le foto o a nessuna sono le uniche scelte valide.
* Il prompt è limitato a 20000 caratteri.
* L'output riguarda al massimo due persone o animali; il movimento, i movimenti della camera, i tagli e l'audio della clip sorgente vengono preservati.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video risultante: la clip sorgente con le persone o gli animali sostituiti dalle tue foto di riferimento. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RecastProNode/it.md)

---
**Source fingerprint (SHA-256):** `3146b6b577ef6874d0f7bea76e4e854e8d72bea821313a800832e0cab803aff5`
