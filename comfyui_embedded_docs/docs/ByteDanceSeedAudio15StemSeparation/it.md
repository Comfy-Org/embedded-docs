# ByteDance Seed Audio 1.5 Stem Separation

Separa l'audio in una traccia vocale, una traccia di effetti sonori e una traccia musicale con ByteDance Seed Audio 1.5. Funziona al meglio su dialoghi, film e video; le canzoni vengono spesso rifiutate dal filtro dei contenuti di ByteDance.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `audio` | Audio da separare, da 2 secondi a 6 minuti. Viene utilizzato solo il primo canale di un input multicanale. | AUDIO | Sì | 2 secondi a 6 minuti |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

**Vincoli:**

* L'audio deve durare tra 2 secondi e 6 minuti.
* L'audio multicanale viene ridotto al suo primo canale prima del caricamento; gli altri canali vengono ignorati.
* Il nodo si interrompe con un errore quando il servizio restituisce meno di tre tracce, cosa che accade quando il filtro dei contenuti rifiuta l'input, ad esempio su molte canzoni.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `vocals` | La traccia vocale isolata (parlato o canto). | AUDIO |
| `effects` | La traccia degli effetti sonori isolata. | AUDIO |
| `music` | La traccia della musica di sottofondo isolata. | AUDIO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/it.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
