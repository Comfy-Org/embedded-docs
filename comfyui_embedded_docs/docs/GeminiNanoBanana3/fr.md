# Gemini Nano Banana 3

Ce nœud génère ou modifie des images avec le modèle Gemini Nano Banana 3 de Google via l'API Comfy. Envoyez un prompt texte pour créer une nouvelle image, ou connectez jusqu'à 14 images de référence et un masque facultatif pour les modifier. L'entrée `resolution` sélectionne une taille de sortie prédéfinie (1K, 2K, 4K ou 8K), chacune avec son propre rapport d'aspect, ou une taille personnalisée en pixels.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `images` | Images de référence facultatives à modifier, jusqu'à 14. Emplacement extensible : connectez `image_1` à `image_14`. | IMAGE | Non | 0 à 14 images |
| `mask` | Peignez en blanc ce qui doit changer dans l'image 1, y compris les ombres, et décrivez uniquement ce changement. Le gris supérieur à 50 % est considéré comme blanc, de sorte que les bords doux n'ont aucun effet, et la modification peut se mélanger légèrement au-delà du bord. La sortie conserve la taille de l'image 1, redimensionnée dans la plage 512 x 512 à 2048 x 2048 si nécessaire ; `resolution` est ignoré. | MASK | Non | - |
| `prompt` | Prompt texte décrivant l'image à générer ou les modifications à appliquer. Ne doit pas être vide. (par défaut : vide) | STRING | Oui | N/A |
| `résolution` | Préréglage de taille de sortie. `1K`, `2K`, `4K` et `8K` exposent chacun une entrée `aspect_ratio` ; `custom` expose `width` et `height`. (par défaut : 1K) | DYNAMIC_COMBO | Oui | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `arrière-plan` | Gestion de l'arrière-plan. `transparent` renvoie des images avec un canal alpha ; `auto` laisse le modèle décider. (par défaut : auto) | COMBO | Oui | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `niveau de réflexion` | Niveau de réflexion utilisé par le modèle avant de répondre. (par défaut : MEDIUM) | COMBO | Oui | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `graine` | Le modèle ignore la graine. Modifiez-la pour exécuter à nouveau le nœud avec les mêmes entrées. (par défaut : 42) | INT | Oui | 0 à 18446744073709551615 |
| `modalités de réponse` | Détermine le format de réponse. `IMAGE` renvoie uniquement des images ; `IMAGE+TEXT` renvoie des images et une réponse texte. Paramètre avancé. | COMBO | Oui | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `invite système` | Instructions fondamentales qui dictent le comportement du modèle. Par défaut, utilise un prompt intégré qui produit toujours une image. Non envoyé lorsqu'un masque est utilisé : les modifications avec masque de Google n'acceptent pas de prompt système. Paramètre avancé. | STRING | Non | N/A |
| `input_detail` | Niveau de détail que le modèle lit dans chaque image d'entrée. Cela modifie rarement les résultats ; les niveaux plus élevés coûtent légèrement plus cher. `auto` utilise la valeur par défaut de Google (`high`). Avec un masque, l'image 1 utilise toujours la valeur par défaut. (par défaut : `"auto"`) | COMBO | Non | `"auto"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"ultra_high"` |

### Entrées de résolution prédéfinie (1K, 2K, 4K, 8K)

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `aspect_ratio` | Rapport d'aspect de sortie. `auto` laisse le modèle choisir ; à 2K et au-dessus avec des images d'entrée, il utilise le rapport de la première image lorsque ce rapport figure dans cette liste, sinon la sortie suit la forme de l'entrée. (par défaut : auto) | COMBO | Oui | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Entrées de résolution personnalisée

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `width` | Largeur de sortie en pixels. (par défaut : 1536) | INT | Oui | 512 à 5632 (pas : 32) |
| `height` | Hauteur de sortie en pixels. (par défaut : 1024) | INT | Oui | 512 à 5632 (pas : 32) |

**Remarque :** Avec la résolution `custom`, largeur × hauteur ne doit pas dépasser 2048 × 2048 pixels, et le rapport d'aspect ne doit pas dépasser 8:1. Les tailles qui dépassent l'une de ces limites déclenchent une erreur.

**Remarque :** Au maximum 14 images de référence peuvent être connectées à l'entrée `images` ; dépasser cette limite déclenche une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `images` | L'image ou les images générées ou modifiées. Les images de même taille sortent en un seul lot ; lorsque les tailles diffèrent, chaque image sort séparément et les nœuds suivants s'exécutent une fois par image. | IMAGE |
| `texte` | Texte renvoyé par le modèle. Vide lorsqu'aucun texte n'est renvoyé, par exemple lorsque `response_modalities` est défini sur `IMAGE`. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/fr.md)

---
**Source fingerprint (SHA-256):** `3600c4450625dc3daae922ad6431267389772269441e08307e62b374fc4cfe0c`
