# Extension vidéo Meta Muse

Meta Muse Video Extend prolonge une vidéo existante guidée par un prompt textuel, à l'aide du modèle Muse Video de Meta.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Modèle à utiliser. | DYNAMIC_COMBO | Oui | `"muse-video-2.0"` |

La sélection d'un modèle dans la liste affiche les paramètres pris en charge par ce modèle. Le seul modèle disponible est `muse-video-2.0` ; ses paramètres sont listés ci-dessous.

### Entrées muse-video-2.0

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `video` | Vidéo à prolonger. Facturée par seconde de vidéo d'entrée. | VIDEO | Oui | 4 à 30 secondes |
| `prompt` | Décrit comment la vidéo se prolonge (au moins 1 caractère). | STRING | Oui | Texte multiligne (au moins 1 caractère) |
| `ratio` | Rapport d'aspect de la vidéo de sortie. | COMBO | Oui | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Durée de la vidéo ajoutée en secondes (par défaut : 10). | INT | Oui | 4 à 30 |
| `seed` | Graine servant à déterminer si le nœud doit être réexécuté ; l'API ne dispose pas de graine, les résultats réels sont donc non déterministes quelle que soit cette valeur (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** La vidéo d'entrée doit être à 24 images/s, durer au moins 4 secondes, ne pas dépasser 50 Mo lorsqu'elle est encodée en MP4, et avoir l'une des tailles suivantes : 1280x720, 720x1280, 960x720, 720x960, 720x720 ou 1680x720. Le prompt doit contenir au moins un caractère.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo prolongée avec audio. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoExtendApi/fr.md)

---
**Source fingerprint (SHA-256):** `8a770cf07270fb8e00b48470ff2f516434603cf9fafd0b3cfc57071cf89c05ef`
