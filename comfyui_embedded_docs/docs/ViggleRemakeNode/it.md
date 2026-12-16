# Viggle Remake

Sostituisce le persone in un video con personaggi provenienti da immagini utilizzando Viggle Remake, mantenendo movimento, camera, tempistica e audio del video. Il costo scala con la durata del video guida. Tre modalità controllano quanta pianificazione il modello esegue prima della modifica.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Il video guida, fino a 100 MB: 5-16 s per normal e planner, 5-60 s per agent. L'output è a 24 fps. | VIDEO | Sì | 5 a 16 secondi (planner, normal)<br>5 a 60 secondi (agent) |
| `modalità` | planner pianifica prima la modifica, circa 736p. normal è la più economica: 480p, un personaggio, e può rimodellare la scena. agent consente a un agente AI di eseguire l'intera modifica, circa 736p, e accetta video fino a 60 s. | DYNAMIC_COMBO | Sì | `"planner"`<br>`"normal"`<br>`"agent"` |

### Input di planner

Questi input compaiono quando `mode` è impostato su `"planner"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `characters` | Fino a 10 personaggi, un'immagine ciascuno, numerati nell'ordine di connessione. | AUTOGROW | Sì | 1 a 10 immagini |
| `targets` | Una riga per personaggio, in ordine: quale persona sostituisce, ad es. 'la ballerina in rosso'. Lasciare vuoto per sostituire la persona principale con il personaggio 1; gli altri personaggi saranno quindi inutilizzati. Predefinito: stringa vuota. | STRING | Sì | - |
| `seed` | Il seed controlla se il nodo deve rieseguire; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

### Input di normal

Questi input compaiono quando `mode` è impostato su `"normal"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `character` | Sostituisce la persona principale nel video. | IMAGE | Sì | - |
| `seed` | Il seed controlla se il nodo deve rieseguire; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

### Input di agent

Questi input compaiono quando `mode` è impostato su `"agent"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `characters` | Fino a 10 personaggi, un'immagine ciascuno, numerati nell'ordine di connessione. | AUTOGROW | Sì | 1 a 10 immagini |
| `instruction` | Descrivi la modifica in parole semplici, ad es. 'sostituisci la ballerina in bianco con il primo personaggio'. Predefinito: stringa vuota. | STRING | Sì | - |
| `seed` | Il seed controlla se il nodo deve rieseguire; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* Ogni input personaggio accetta esattamente un'immagine; un batch genera un errore. Scegli un'immagine per ogni input.
* Il video guida deve essere fino a 100 MB e della durata di 5 a 16 secondi nelle modalità `planner` e `normal`, oppure di 5 a 60 secondi nella modalità `agent`.
* Nella modalità `planner`, `targets` richiede una riga per ogni personaggio connesso; più righe rispetto ai personaggi generano un errore. Con `targets` vuoto, il personaggio 1 sostituisce la persona principale.
* L'output è a 24 fps.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video modificato: il video guida con le persone sostituite dai personaggi che hai connesso. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleRemakeNode/it.md)

---
**Source fingerprint (SHA-256):** `109b4d91000580f8b13211fd61b91e7b71ccd5483f085e92204dda4aace80c61`
