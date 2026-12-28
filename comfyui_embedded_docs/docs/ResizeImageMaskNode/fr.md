# Redimensionner image/masque

Le nœud Resize Image/Mask propose plusieurs méthodes pour modifier les dimensions d’une image ou d’un masque en entrée. Il peut effectuer une mise à l’échelle par un multiplicateur, définir des dimensions spécifiques, correspondre à la taille d’une autre entrée ou ajuster en fonction du nombre de pixels, en utilisant diverses méthodes d’interpolation pour la qualité.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
| --- | --- | --- | --- | --- |
| `input` | L’image ou le masque à redimensionner. | IMAGE ou MASK | Oui | N/A |
| `resize_type` | La méthode utilisée pour déterminer la nouvelle taille. Les paramètres requis changent selon le type sélectionné. | COMBO | Oui | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | Le facteur de mise à l’échelle. Requis lorsque `resize_type` est `SCALE_BY` (par défaut : 1.00). | FLOAT | Non | 0.01 à 8.0 |
| `width` | La largeur cible en pixels. Requis lorsque `resize_type` est `SCALE_DIMENSIONS` ou `SCALE_WIDTH` (par défaut : 512). | INT | Non | 0 à 16384 |
| `height` | La hauteur cible en pixels. Requis lorsque `resize_type` est `SCALE_DIMENSIONS` ou `SCALE_HEIGHT` (par défaut : 512). | INT | Non | 0 à 16384 |
| `crop` | La méthode de recadrage à appliquer lorsque les dimensions ne correspondent pas au rapport d’aspect. Disponible uniquement lorsque `resize_type` est `SCALE_DIMENSIONS` ou `MATCH_SIZE` (par défaut : "center"). | COMBO | Non | `"disabled"`<br>`"center"` |
| `longer_size` | La taille cible du côté le plus long de l’image. Requis lorsque `resize_type` est `SCALE_LONGER_DIMENSION` (par défaut : 512). | INT | Non | 0 à 16384 |
| `shorter_size` | La taille cible du côté le plus court de l’image. Requis lorsque `resize_type` est `SCALE_SHORTER_DIMENSION` (par défaut : 512). | INT | Non | 0 à 16384 |
| `megapixels` | Le nombre total cible de mégapixels. Requis lorsque `resize_type` est `SCALE_TOTAL_PIXELS` (par défaut : 1.0). | FLOAT | Non | 0.01 à 16.0 |
| `match` | Une image ou un masque dont les dimensions serviront de référence pour redimensionner l’entrée. Requis lorsque `resize_type` est `MATCH_SIZE`. | IMAGE ou MASK | Non | N/A |
| `multiple` | Le nombre par lequel la largeur et la hauteur sont rendues divisibles ; utile pour l’alignement des latents (p. ex. 8 ou 64). Requis lorsque `resize_type` est `SCALE_TO_MULTIPLE` ou `STRETCH_TO_MULTIPLE` (par défaut : 8). `SCALE_TO_MULTIPLE` redimensionne à la taille arrondie vers le bas au multiple le plus proche, qui n’est jamais supérieure à l’entrée, puis effectue un recadrage centré sur cette taille ; il renvoie l’entrée inchangée lorsqu’une dimension est inférieure à `multiple`. `STRETCH_TO_MULTIPLE` redimensionne chaque dimension à la baisse jusqu’au multiple le plus proche sans recadrage, mais jamais en dessous de `multiple`. Une dimension inférieure à `multiple` est augmentée jusqu'à `multiple`. | INT | Non | 1 à 16384 |
| `scale_method` | L’algorithme d’interpolation utilisé pour la mise à l’échelle (par défaut : "area"). | COMBO | Oui | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"`<br>`"ravu"` |

**Remarque :** Le paramètre `crop` est disponible et pertinent uniquement lorsque `resize_type` est défini sur `SCALE_DIMENSIONS` ou `MATCH_SIZE`. Lors de l’utilisation de `SCALE_WIDTH` ou `SCALE_HEIGHT`, l’autre dimension est automatiquement mise à l’échelle pour conserver le rapport d’aspect d’origine.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `resized` | L’image ou le masque redimensionné, correspondant au type de données de l’entrée. | IMAGE ou MASK |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/fr.md)

---
**Source fingerprint (SHA-256):** `6155e5d5d98a2c7b14099bb42f4234f8da1a0fe714a10c16096546fbf6ad0a8c`
