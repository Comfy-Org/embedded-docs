# Gemini Nano Banana 3 SVG

Il nodo Gemini Nano Banana 3 SVG trasforma un design in un SVG a livelli modificabile, modifica un design SVG esistente o ne crea uno nuovo da un prompt testuale, utilizzando la modalità di stratificazione SVG di Gemini Nano Banana 3.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagini` | Design opzionali da convertire o immagini di riferimento, fino a 14. Slot espandibile: collega le immagini da `image_1` a `image_14`. | AUTOGROW | Sì | Fino a 14 immagini |
| `prompt` | Descrivi l'SVG da creare, oppure la conversione e le modifiche da applicare al design di input (predefinito: vuoto, almeno 1 carattere). | STRING | Sì | Testo multiriga (almeno 1 carattere) |
| `risoluzione` | Nitidezza delle foto incorporate nell'SVG quando si ingrandisce o si stampa. Entrambe hanno lo stesso aspetto a dimensione normale. | COMBO | Sì | `"1K"`<br>`"2K"` |
| `livello_di_ragionamento` | Livelli più alti aggiungono più dettagli vettoriali, ma richiedono più tempo e costano di più (predefinito: `"MEDIUM"`). | COMBO | Sì | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `seme` | Il modello ignora il seed. Modificalo per eseguire nuovamente il nodo con gli stessi input (predefinito: 42). | INT | Sì | 0 a 18446744073709551615 |
| `prompt_di_sistema` | Istruzioni fondamentali che determinano il comportamento dell'IA (predefinito: prompt di sistema integrato di Gemini per le immagini). | STRING | No | Testo multiriga |

**Nota:** Il prompt deve contenere almeno un carattere non di spaziatura. `system_prompt` è un input avanzato; se lasciato vuoto, il nodo non utilizza alcuna istruzione di sistema oltre a quella predefinita del modello.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `svg` | Il documento SVG a livelli generato. | SVG |
| `immagine` | Il rendering di Google del design finale. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3SVG/it.md)

---
**Source fingerprint (SHA-256):** `7e245f690130f5086b7f407f774cb5e607c4e5081af0ffaa84cf0901178d4f07`
