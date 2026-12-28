# Condizionamento Direct3D-V3

Il nodo Direct3D-V3 Conditioning codifica le immagini di riferimento e voxelizza la mesh nella struttura sparsa del primo stadio Direct3D-V3. Gli stadi sono 512, 1024 e 1536, ciascuno con il proprio modello; la cascata può iniziare da uno qualsiasi di essi e il nodo Direct3D-V3 Upsample Stage configura i successivi.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `clip_vision` | Modello di visione DINOv3 ViT-H/16+ utilizzato per codificare le immagini. | CLIP_VISION | Sì | N/A |
| `risoluzione` | Griglia SDF di questo stadio; utilizzare il modello con la stessa risoluzione. Le immagini vengono codificate anche per gli stadi successivi (predefinito: `"512"`). | COMBO | Sì | `"512"`<br>`"1024"`<br>`"1536"` |
| `mesh` | La mesh grezza nell'orientamento dell'immagine frontale. | MESH | Sì | N/A |
| `front_image` | L'immagine frontale, allineata con la mesh. I render in clay o le immagini con normal map offrono il massimo dettaglio della superficie; il dettaglio solo dipinto in una foto a colori viene in gran parte perso. | IMAGE | Sì | N/A |
| `front_mask` | Maschera del primo piano, ad esempio da Remove Background. Senza di essa, l'intera immagine costituisce il soggetto. | MASK | No | N/A |
| `left_image` | Il lato sinistro del personaggio, visto di fronte e illuminato come l'immagine frontale. Ogni passaggio predice anche la mesh da ciascuna vista aggiuntiva, fondendola dove la superficie è rivolta verso quella vista. | IMAGE | No | N/A |
| `left_mask` | Maschera del primo piano dell'immagine sinistra. | MASK | No | N/A |
| `back_image` | Il lato posteriore del personaggio, visto di fronte e illuminato come l'immagine frontale. Ogni passaggio predice anche la mesh da ciascuna vista aggiuntiva, fondendola dove la superficie è rivolta verso quella vista. | IMAGE | No | N/A |
| `back_mask` | Maschera del primo piano dell'immagine posteriore. | MASK | No | N/A |
| `right_image` | Il lato destro del personaggio, visto di fronte e illuminato come l'immagine frontale. Ogni passaggio predice anche la mesh da ciascuna vista aggiuntiva, fondendola dove la superficie è rivolta verso quella vista. | IMAGE | No | N/A |
| `right_mask` | Maschera del primo piano dell'immagine destra. | MASK | No | N/A |
| `top_image` | La parte superiore del personaggio, vista direttamente dall'alto con il retro rivolto verso l'alto dell'immagine e illuminata come l'immagine frontale. Ogni passaggio predice anche la mesh da ciascuna vista aggiuntiva, fondendola dove la superficie è rivolta verso quella vista. | IMAGE | No | N/A |
| `top_mask` | Maschera del primo piano dell'immagine dall'alto. | MASK | No | N/A |
| `bottom_image` | La parte inferiore del personaggio, vista direttamente dal basso con il retro rivolto verso l'alto dell'immagine e illuminata come l'immagine frontale. Ogni passaggio predice anche la mesh da ciascuna vista aggiuntiva, fondendola dove la superficie è rivolta verso quella vista. | IMAGE | No | N/A |
| `bottom_mask` | Maschera del primo piano dell'immagine dal basso. | MASK | No | N/A |

**Nota:** Gli input delle viste aggiuntive (sinistra, posteriore, destra, alto, basso) sono facoltativi e contrassegnati come avanzati. Gli input delle maschere vengono interpolati alla dimensione dell'immagine quando differiscono. Utilizzare il modello la cui risoluzione corrisponde allo stadio selezionato.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `positivo` | Condizionamento positivo con le immagini codificate e la struttura sparsa voxelizzata di questo stadio. | CONDITIONING |
| `negativo` | Condizionamento negativo per questo stadio. | CONDITIONING |
| `LATENT` | Il latente prodotto per questo stadio, da fornire a un sampler; il latente campionato va al nodo Upsample Stage. | LATENT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Conditioning/it.md)

---
**Source fingerprint (SHA-256):** `e3bf8f397b3581fbe08ce02e695516605fded4bf5d5698ff2362e0cff51b43ce`
