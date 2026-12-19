# Quiver Icon Set

Genera un set coordinato di icone SVG a partire da un unico brief di stile condiviso utilizzando Quiver AI. Elenca un soggetto per riga, descrivi l'aspetto una sola volta e il nodo restituisce un SVG per soggetto riuscito nell'ordine in cui i soggetti sono stati elencati. Immagini di riferimento di stile facoltative, un id di stile salvato e i widget di stile (colori, larghezza del tratto, estremità della linea, stile di riempimento) mantengono le icone coerenti tra un'esecuzione e l'altra.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `style_reference_images` | Slot espandibile: collega una o più icone esistenti facoltative (`ref_1`, `ref_2`, ...) di cui il set copia lo stile. | IMAGE | No | 0 a 14 immagini |
| `subjects` | Un soggetto per icona per riga, fino a 9. I soggetti devono essere diversi tra loro; le righe vuote vengono ignorate. | STRING | Sì | Testo multiriga |
| `model` | Modello con cui disegnare il set. `"arrow-2.5-telos"` analizza maggiormente la struttura e mantiene meglio i dettagli nelle icone complesse, a un prezzo superiore di circa il 50%. (predefinito: `"arrow-2.5"`) | COMBO | Sì | `"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `style_prompt` | L'aspetto condiviso da ogni icona del set, come spessore del tratto, terminali delle linee, angoli, colore e livello di dettaglio da utilizzare. (predefinito: vuoto) | STRING | No | Testo multiriga |
| `style_ref` | Un id di stile salvato da un'esecuzione precedente, per disegnare nuovi soggetti con lo stesso stile. Ha la precedenza sul prompt di stile, sulle immagini di riferimento e sui widget di stile riportati di seguito. (predefinito: vuoto) | STRING | No | - |
| `save_style` | Chiedi a Quiver di salvare lo stile di questa esecuzione e restituirne l'id, così che le esecuzioni successive possano estendere il set. Soggetto alla politica di archiviazione della tua organizzazione Quiver. (predefinito: False) | BOOLEAN | No | `True`<br>`False` |
| `colors` | Colori esadecimali separati da virgola con cui disegnare il set, ad esempio `#0f172a, #f97316`. Lascia vuoto per consentire al modello di scegliere. (predefinito: vuoto) | STRING | No | - |
| `stroke_width` | Larghezza esatta del tratto per ogni contorno, in unità utente. 0 consente al modello di scegliere. (predefinito: 0) | FLOAT | No | 0.0 a 1000.0 (passo: 0.25) |
| `line_cap` | Come vengono disegnate le estremità aperte dei tratti. (predefinito: `"default"`) | COMBO | No | `"default"`<br>`"butt"`<br>`"round"`<br>`"square"` |
| `fill_style` | Indica se le icone sono disegnate come contorni o come forme riempite. (predefinito: `"default"`) | COMBO | No | `"default"`<br>`"outline"`<br>`"solid"` |
| `width` | Larghezza della tela SVG di output (viewBox), in unità utente. Imposta sia `width` sia `height` per controllare dimensioni e proporzioni dell'output; lascia uno dei due a 0 per consentire al modello di scegliere, cosa che di solito produce una tela quadrata. Parametro avanzato (predefinito: 0). | INT | No | 0 a 8192 |
| `height` | Altezza della tela SVG di output (viewBox), in unità utente. Imposta sia `width` sia `height` per controllare dimensioni e proporzioni dell'output; lascia uno dei due a 0 per consentire al modello di scegliere, cosa che di solito produce una tela quadrata. Parametro avanzato (predefinito: 0). | INT | No | 0 a 8192 |
| `seed` | Seed per determinare se il nodo deve essere rieseguito; i risultati effettivi non sono deterministici indipendentemente dal seed. Questo parametro dispone della funzionalità «control after generate» (predefinito: 42). | INT | No | 0 a 2147483647 |

**Nota:** Inserisci almeno un soggetto per icona, altrimenti il nodo genera un errore. Vengono inviati al massimo 9 soggetti e ciascun soggetto è limitato a 256 caratteri; qualsiasi riga oltre la nona viene ignorata e un soggetto più lungo di 256 caratteri viene rifiutato. Quando `style_ref` è impostato, ha la precedenza sul prompt di stile, sulle immagini di riferimento e sui widget di stile, che non vengono inviati. I soggetti per cui il disegno non riesce vengono saltati con un avviso nel log; quando non viene disegnata alcuna icona, il nodo genera un errore.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `SVG` | Un SVG per soggetto riuscito, nell'ordine in cui i soggetti sono stati elencati. | SVG |
| `style_ref` | L'id di stile salvato, quando `save_style` lo ha richiesto e Quiver lo ha salvato. Reintroducilo in `style_ref` per aggiungere soggetti con lo stesso stile. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverIconsNode/it.md)

---
**Source fingerprint (SHA-256):** `d959ae0b1126d1740e26a7b9b8ead10625314b12e4940147acf0427c978a6490`
