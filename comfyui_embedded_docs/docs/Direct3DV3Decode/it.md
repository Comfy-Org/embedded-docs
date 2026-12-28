# Decodifica Direct3D-V3

Il nodo Direct3D-V3 Decode estrae la superficie dell'SDF campionato con Surface Nets, nel sistema di riferimento della mesh di input. Riconverte il latente prodotto da un passaggio di campionamento Direct3D-V3 in una mesh.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `campioni` | Righe latenti SDF campionate da decodificare. Ogni riga viene posizionata nel sistema di riferimento della mesh da cui proviene. | LATENT | Sì | N/A |

**Nota:** Quando il batch contiene una sola riga latente, l'output è una singola mesh; più righe vengono raggruppate in un batch di mesh variabile.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|-----------|
| `mesh` | La mesh di superficie estratta. | MESH |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Decode/it.md)

---
**Source fingerprint (SHA-256):** `223113801987132073fcccecf5e5f90bd005c205508cd20283a253313c895c49`
