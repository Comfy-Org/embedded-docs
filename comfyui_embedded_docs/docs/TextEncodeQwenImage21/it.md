# Codifica testo Qwen Image 2.1

Il nodo TextEncodeQwenImage21 codifica un prompt e un prompt negativo per il modello Qwen-Image 2.1, allegando facoltativamente immagini di riferimento. Le immagini di riferimento vengono viste dal text encoder e, quando è connesso un VAE, vengono anche codificate come latenti che vengono inseriti nella sequenza, così il condizionamento trasporta sia l'istruzione testuale che il riferimento visivo. Il nodo restituisce i condizionamenti positivo e negativo insieme a un latente vuoto della dimensione della prima immagine di riferimento, pronto per il campionamento.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `clip` | Il text encoder di Qwen-Image 2.1 utilizzato per tokenizzare e codificare i prompt. | CLIP | Sì | - |
| `prompt` | Prompt testuale che descrive l'immagine da generare o la modifica da applicare. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `negative_prompt` | Prompt testuale che descrive ciò che il risultato deve evitare. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `vae` | VAE utilizzato per codificare le immagini di riferimento in latenti di riferimento. Se omesso, le immagini di riferimento condizionano il risultato solo tramite il text encoder. | VAE | No | - |
| `resolution` | Le immagini di riferimento vengono ridimensionate a circa `resolution` x `resolution` pixel, in multipli di 32, mantenendo le proporzioni. 0 mantiene ciascun riferimento alla propria dimensione, arrotondata a un multiplo di 32 (predefinito: 1024). | INT | Sì | 0 a 4096 (passo 32) |
| `images` | Immagini di riferimento, viste dal text encoder e inserite nella sequenza come latenti VAE. Slot espandibile: connetti fino a 16 immagini (`image_1` ... `image_16`). | IMAGE | No | 0 a 16 immagini |
| `targets` | Numero di immagini target generate insieme in un unico latente, per modelli addestrati a predire più immagini allineate congiuntamente. (predefinito: 1) Questa è un'impostazione avanzata. | INT | No | 1 a 16 |

Il latente vuoto in output ha la dimensione della prima immagine di riferimento connessa, oppure di `resolution` quando non è connessa alcuna immagine di riferimento. Esegui il campionamento sul latente restituito da questo nodo: qualsiasi altra dimensione altera la modifica. Quando è connesso un VAE, gli stessi latenti di riferimento vengono allegati sia al condizionamento positivo che a quello negativo, così un singolo passo del sampler può denoisare entrambi. Quando `targets` è maggiore di 1, il latente contiene quel numero di immagini target in un unico batch, per modelli addestrati a predire più immagini allineate congiuntamente.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `positive` | Condizionamento codificato per il prompt, che trasporta i latenti di riferimento quando è connesso un VAE. | CONDITIONING |
| `negative` | Condizionamento codificato per il prompt negativo, con gli stessi latenti di riferimento. | CONDITIONING |
| `latent` | Latente vuoto della dimensione della prima immagine di riferimento, oppure 1024 x 1024 quando non è connessa alcuna immagine di riferimento. | LATENT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeQwenImage21/it.md)

---
**Source fingerprint (SHA-256):** `4b12d9a6e5b9c54e3d46e6bcb12f35fe57f73720071ed538aaefab665ebad2b2`
