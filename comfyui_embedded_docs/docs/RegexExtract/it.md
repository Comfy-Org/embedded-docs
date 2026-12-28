# Estrai Testo

Il nodo RegexExtract cerca pattern nel testo utilizzando espressioni regolari. Può trovare la prima corrispondenza, tutte le corrispondenze, gruppi specifici dalle corrispondenze o tutti i gruppi in più corrispondenze. Il nodo supporta vari flag regex per la distinzione tra maiuscole e minuscole, la corrispondenza multilinea e il comportamento dotall.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `stringa` | Il testo di input in cui cercare i pattern | STRING | Sì | - |
| `pattern_regex` | Il pattern di espressione regolare da cercare | STRING | Sì | - |
| `modalità` | La modalità di estrazione determina quali parti delle corrispondenze vengono restituite (predefinito: "First Match") | COMBO | Sì | "First Match"<br>"All Matches"<br>"First Group"<br>"All Groups" |
| `maiuscole/minuscole` | Indica se ignorare maiuscole e minuscole durante la corrispondenza (predefinito: True) | BOOLEAN | No | - |
| `multilinea` | Indica se trattare la stringa come più righe (predefinito: False) | BOOLEAN | No | - |
| `dotall` | Indica se il punto (.) corrisponde ai caratteri di nuova riga (predefinito: False) | BOOLEAN | No | - |
| `indice_gruppo` | L'indice del gruppo di cattura da estrarre quando si utilizzano le modalità gruppo (predefinito: 1) | INT | No | 0-100 |

**Nota:** Quando si utilizzano le modalità "First Group" o "All Groups", il parametro `group_index` specifica quale gruppo di cattura estrarre. Il gruppo 0 rappresenta l'intera corrispondenza, mentre i gruppi 1+ rappresentano i gruppi di cattura numerati nel pattern regex. In modalità "All Groups", le corrispondenze senza gruppi di cattura vengono saltate, quindi il gruppo 0 con un pattern senza gruppi di cattura non restituisce voci.

## Output

| Nome output | Descrizione | Tipo di dato |
| --- | --- | --- |
| `output` | Il testo estratto in base alla modalità e ai parametri selezionati | STRING |
| `corrispondenze` | Ogni valore estratto come lista, con una voce per corrispondenza, o per gruppo di cattura selezionato nelle modalità gruppo. In modalità "All Matches", se il pattern contiene gruppi di cattura, ogni voce è il primo gruppo di cattura di quella corrispondenza invece della corrispondenza completa. In modalità "All Groups", le corrispondenze senza gruppi di cattura vengono saltate, quindi un pattern senza gruppi di cattura restituisce una lista vuota anche con `group_index` impostato a 0. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RegexExtract/it.md)

---
**Source fingerprint (SHA-256):** `f2227f2dba0f418bddf5d15460661e84ec5e0d70face892b5bc3dcaee2c090a1`
