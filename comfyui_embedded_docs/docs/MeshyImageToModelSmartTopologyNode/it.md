# Meshy: da immagine a modello (topologia intelligente)

Questo nodo genera una mesh pronta per il gioco a partire da un'immagine di riferimento con un numero di facce target: triangoli con Meshy T2.5, e quad o triangoli con Meshy T3 Preview. La topologia viene costruita direttamente al polycount richiesto invece di essere decimata successivamente, quindi il risultato è pronto per un motore di gioco senza una passata di retopologia separata. I quad vengono mantenuti nell'output FBX; il GLB è triangolato.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `modello` | Selettore del modello. `"meshy-t2.5"` costruisce una mesh di triangoli; `"meshy-t3-preview"` costruisce quad o triangoli. Selezionando un modello vengono mostrati di seguito i relativi input. | DYNAMIC_COMBO | Sì | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `immagine` | L'immagine di riferimento da cui viene generato il modello. | IMAGE | Sì | - |
| `target_polycount` | Numero approssimativo di facce nella mesh generata; con `"meshy-t3-preview"` e `"quad"`, indica il numero di quad, quindi il risultato è a prevalenza di quad. Predefinito: 15000. | INT | Sì | 100 a 30000 (triangolo)<br>100 a 15000 (quad) |
| `should_texture` | Determina se vengono generate le texture. `"false"` salta la fase di texturing e restituisce una mesh non texturizzata. | DYNAMIC_COMBO | Sì | `"true"`<br>`"false"` |
| `enable_pbr` | Genera PBR Maps (metallic, roughness, normal) oltre al colore di base. Questo input è disponibile solo quando `should_texture` è impostato su `"true"`. Predefinito: `False`. | BOOLEAN | No | - |
| `texture_prompt` | Prompt testuale per guidare il processo di texturing. Massimo 800 caratteri. Non può essere usato contemporaneamente a `texture_image`. Questo input è disponibile solo quando `should_texture` è impostato su `"true"`. Predefinito: `""` (stringa vuota). | STRING | No | 1 a 800 caratteri |
| `texture_image` | Immagine di riferimento per il processo di texturing. È possibile usare solo uno tra `texture_image` e `texture_prompt` alla volta. Questo input è disponibile solo quando `should_texture` è impostato su `"true"`. | IMAGE | No | - |
| `texture_resolution` | Risoluzione della texture. Risoluzioni più alte catturano più dettagli della superficie. Questo input è disponibile solo quando `should_texture` è impostato su `"true"`. | COMBO | No | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pose_mode` | La posa del personaggio generato. Una stringa vuota richiede nessuna posa specifica. Questa è un'impostazione avanzata. Predefinito: `""` (stringa vuota). | COMBO | Sì | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `seme` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

### Input di meshy-t3-preview

Disponibili quando `model` è impostato su `"meshy-t3-preview"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `topology` | Topologia della mesh generata. I quad vengono mantenuti nell'output FBX; il GLB è triangolato. Con `"quad"`, `target_polycount` conta i quad ed è limitato a 100-15.000; con `"triangle"` conta i triangoli fino a 30.000. Predefinito: `"quad"`. | COMBO | Sì | `"quad"`<br>`"triangle"` |

**Nota:** Gli input `enable_pbr`, `texture_prompt`, `texture_image` e `texture_resolution` sono disponibili solo quando `should_texture` è impostato su `"true"`.

**Vincoli:**

* `target_polycount` imposta il numero di facce con cui viene costruita la mesh, non un limite applicato dopo la generazione. Nella modalità quad di `"meshy-t3-preview"` conta i quad (100-15.000) e il risultato è a prevalenza di quad.
* Quando `should_texture` è impostato su `"true"`, `texture_prompt` e `texture_image` non possono essere usati contemporaneamente. Se vengono forniti entrambi, il nodo genera un errore.
* `texture_prompt` ha una lunghezza massima di 800 caratteri.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `meshy_task_id` | L'identificatore univoco dell'attività Meshy API. | MESHY_TASK_ID, STRING |
| `GLB` | Il modello 3D generato in formato GLB. | FILE3DGLB |
| `FBX` | Il modello 3D generato in formato FBX. | FILE3DFBX |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/it.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
