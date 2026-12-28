# Immagine MOSS

Il nodo MOSS Image genera un'immagine a partire da un prompt testuale con l'API MOSS Image, facoltativamente guidata da bounding box che posizionano oggetti e testo nel layout. Collega i box dal nodo Create Bounding Boxes per controllare dove vengono posizionati gli elementi.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Cosa generare. Con le bounding box, descrivi qui la scena complessiva e lo stile. Prompt e box insieme funzionano al meglio sotto i 10.000 caratteri (predefinito: vuoto). | STRING | Sì | Da 1 a 32000 caratteri |
| `riquadri_di_delimitazione` | Bounding box facoltative da Create Bounding Boxes che posizionano oggetti o testo nell'immagine. Le posizioni sono relative alla tela, quindi fornisci una tela con le proporzioni dell'immagine. | ARRAY | No | N/A |
| `modello` | SFT rende il testo in modo più affidabile. Base è il modello prima del fine-tuning, con un aspetto diverso (predefinito: `"MOSS-Image-SFT-1.0"`). | COMBO | Sì | `"MOSS-Image-SFT-1.0"`<br>`"MOSS-Image-Base-1.0"` |
| `aspect_ratio` | Proporzioni dell'immagine generata (predefinito: `"1:1"`). | COMBO | Sì | `"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `risoluzione` | Livello di risoluzione dell'output. Le dimensioni 2K hanno circa il doppio dei pixel rispetto a 1K (predefinito: `"1K"`). | COMBO | Sì | `"1K"`<br>`"2K"` |
| `negative_prompt` | Cosa mostrare meno. Non ha effetto con guidance scale pari a 1 (predefinito: vuoto). | STRING | Sì | Testo multiriga (fino a 32000 caratteri) |
| `prompt_enhance` | Consente a MOSS di riscrivere il prompt con maggiori dettagli, il che è soprattutto utile per i prompt brevi. I risultati variano quindi anche con lo stesso seed. Non viene usato né addebitato quando sono collegate le bounding box (predefinito: False). | BOOLEAN | Sì | False<br>True |
| `seme` | Seed per la generazione (predefinito: 42). | INT | Sì | Da 0 a 2147483647 |
| `guidance_scale` | Quanto seguire fedelmente il prompt. MOSS consiglia da 3 a 6, valori più alti per i prompt brevi (predefinito: 3.0). | FLOAT | Sì | Da 1.0 a 10.0 (passo 0.1) |
| `passaggi` | Meno passaggi sono più veloci ma meno dettagliati. MOSS consiglia almeno 50 (predefinito: 50). | INT | Sì | Da 1 a 100 |
| `filigrana` | Indica se aggiungere all'immagine una filigrana "AI generated" (predefinito: False). | BOOLEAN | Sì | False<br>True |

**Nota:** Il prompt deve contenere almeno un carattere ed entrambi i prompt sono limitati a 32000 caratteri. Quando sono collegate le bounding box, il prompt viene inviato come descrizione del layout costruita dalle box, mentre `prompt_enhance` viene ignorato e non addebitato.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `IMAGE` | L'immagine generata. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MossImageNode/it.md)

---
**Source fingerprint (SHA-256):** `75353d181e379346a63c3f719a308d74aa8c4de1ab0883c9db06f89da5e1c7c9`
