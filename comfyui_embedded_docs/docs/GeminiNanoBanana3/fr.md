# Gemini Nano Banana 3

Ce nœud génère ou modifie des images avec le modèle Gemini Nano Banana 3 de Google via l'API Comfy. Envoyez une invite textuelle pour créer une nouvelle image, ou connectez jusqu'à 14 images de référence pour les modifier. L'entrée `resolution` sélectionne une taille de sortie prédéfinie (1K, 2K, 4K ou 8K), chacune avec son propre rapport d'aspect, ou une taille personnalisée en pixels.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `images` | Images de référence facultatives à modifier, jusqu'à 14. Emplacement extensible : connectez `image_1` à `image_14`. | IMAGE | Non | 0 à 14 images |
| `prompt` | Invite textuelle décrivant l'image à générer ou les modifications à appliquer. Ne doit pas être vide. (par défaut : vide) | STRING | Oui | N/A |
| `resolution` | Préréglage de taille de sortie. `1K`, `2K`, `4K` et `8K` exposent chacun une entrée `aspect_ratio` ; `custom` expose `width` et `height`. (par défaut : 1K) | DYNAMIC_COMBO | Oui | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `background` | Gestion de l'arrière-plan. `transparent` renvoie des images avec un canal alpha ; `auto` laisse le modèle décider. (par défaut : auto) | COMBO | Oui | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `thinking_level` | Niveau de réflexion utilisé par le modèle avant de répondre. (par défaut : MEDIUM) | COMBO | Oui | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `seed` | Le modèle ignore la graine. Modifiez-la pour exécuter à nouveau le nœud avec les mêmes entrées. (par défaut : 42) | INT | Oui | 0 à 18446744073709551615 |
| `response_modalities` | Détermine le format de la réponse. `IMAGE` renvoie uniquement des images ; `IMAGE+TEXT` renvoie des images et une réponse textuelle. Paramètre avancé. | COMBO | Oui | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `system_prompt` | Instructions fondamentales qui dictent le comportement du modèle. Par défaut, une invite intégrée qui produit toujours une image. Paramètre avancé. | STRING | Non | N/A |

### Entrées de résolution prédéfinie (1K, 2K, 4K, 8K)

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `aspect_ratio` | Rapport d'aspect de sortie. `auto` laisse le modèle choisir ; à partir de 2K et au-delà avec des images d'entrée, il utilise le rapport d'aspect de la première image lorsque ce rapport figure dans cette liste ; sinon, la sortie suit la forme de l'entrée. (par défaut : auto) | COMBO | Oui | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Entrées de résolution personnalisée

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `width` | Largeur de sortie en pixels. (par défaut : 1536) | INT | Oui | 512 à 5632 (pas : 32) |
| `height` | Hauteur de sortie en pixels. (par défaut : 1024) | INT | Oui | 512 à 5632 (pas : 32) |

**Remarque :** Avec la résolution `custom`, largeur × hauteur ne doit pas dépasser 2048 × 2048 pixels, et le rapport d'aspect ne doit pas dépasser 8:1. Les tailles qui enfreignent l'une ou l'autre de ces limites lèvent une erreur.

**Remarque :** Au plus 14 images de référence peuvent être connectées à l'entrée `images` ; dépasser cette limite lève une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `images` | L'image ou les images générées ou modifiées. Les images de même taille sortent en un seul lot ; lorsque les tailles diffèrent, chaque image sort séparément et les nœuds suivants s'exécutent une fois par image. | IMAGE |
| `text` | Texte renvoyé par le modèle. Vide lorsqu'aucun texte n'est renvoyé, par exemple lorsque `response_modalities` est défini sur `IMAGE`. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/fr.md)

---
**Source fingerprint (SHA-256):** `4d2036730548cc9c0cdd6d57a3db491c3efabb4884e2db0af33bc72cb3ab36c4`
