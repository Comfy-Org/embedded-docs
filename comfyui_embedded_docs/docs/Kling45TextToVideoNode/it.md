# Kling 4.5 Text to Video

Genera un video con audio a partire da un prompt testuale con il modello Kling 4.5. A 480p il risultato è una bozza: collega l'output `draft_id` del nodo a Kling 4.5 Draft to Final per renderizzare lo stesso video a 1080p.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Selettore del modello. `"kling-4.5-preview"` genera bozze a 480p o versioni finali a 1080p, della durata da 3 a 45 secondi. La selezione di un modello mostra i relativi input di seguito. | DYNAMIC_COMBO | Sì | `"kling-4.5-preview"` |

### Input di kling-4.5-preview

Questi input compaiono quando `model` è impostato su `"kling-4.5-preview"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Descrizione testuale del video da generare. Deve contenere almeno un carattere. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. Un risultato a 480p è una bozza: Kling 4.5 Draft to Final lo trasforma nello stesso video a 1080p. Predefinito: `"480p"`. | COMBO | Sì | `"480p"`<br>`"1080p"` |
| `aspect_ratio` | Rapporto d'aspetto del video di output. Predefinito: `"16:9"`. | COMBO | Sì | `"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"21:9"`<br>`"4:3"`<br>`"3:4"` |
| `duration` | Durata del video generato in secondi. Predefinito: 5. | INT | Sì | 3 a 45 |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* Solo i risultati a 480p sono bozze. Quando `resolution` è impostato su `"1080p"`, scollega l'output `draft_id`; un `draft_id` collegato genera un errore.
* L'output `draft_id` identifica l'attività, così un risultato a 480p può essere successivamente renderizzato a 1080p da Kling 4.5 Draft to Final.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video generato, scaricato dal provider al completamento dell'attività. | VIDEO |
| `draft_id` | ID Kling di un risultato a 480p. Collegalo a Kling 4.5 Draft to Final per renderizzare la versione finale a 1080p. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45TextToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `564dac82fd84aba9fc4716c8d0eb0e1256e5cd7947e644ee12e18c18731045f6`
