# Vidéo Meta Muse

Meta Muse Video génère une vidéo avec audio à partir d'une invite textuelle en utilisant le modèle Muse Video de Meta. Les images de référence et les clips audio sont facultatifs : une seule image de référence est utilisée comme première image, et l'invite peut faire référence aux entrées connectées sous la forme @Image1, @Audio1, etc.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Modèle à utiliser. | DYNAMIC_COMBO | Oui | `"muse-video-2.0"` |

La sélection d'un modèle dans la liste affiche les paramètres pris en charge par ce modèle. Le seul modèle disponible est `muse-video-2.0` ; ses paramètres sont listés ci-dessous.

### Entrées muse-video-2.0

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `reference_images` | Jusqu'à 20 images de référence. Une seule image est utilisée comme première image. Emplacement extensible : connectez des images à `image_1` jusqu'à `image_20`. | AUTOGROW | Oui | Jusqu'à 20 images |
| `reference_audios` | Jusqu'à 5 clips audio de référence. Emplacement extensible : connectez des clips audio à `audio_1` jusqu'à `audio_5`. | AUTOGROW | Oui | Jusqu'à 5 clips audio |
| `prompt` | Décrit la vidéo. Faites référence aux entrées connectées sous la forme @Image1, @Audio1, ..., numérotées dans l'ordre des entrées (au moins 1 caractère). | STRING | Oui | Texte multiligne (au moins 1 caractère) |
| `ratio` | Format d'image de la vidéo de sortie. | COMBO | Oui | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Durée de la vidéo de sortie en secondes (par défaut : 10). | INT | Oui | 4 à 30 |
| `seed` | Graine servant à déterminer si le nœud doit être réexécuté ; l'API n'a pas de graine, les résultats réels sont donc non déterministes quelle que soit cette valeur (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** L'invite doit contenir au moins un caractère. Le paramètre `seed` contrôle uniquement le moment où le nœud est réexécuté ; il n'est pas envoyé à l'API, les résultats générés sont donc non déterministes.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo générée avec audio. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoApi/fr.md)

---
**Source fingerprint (SHA-256):** `a5a4706c27a9c39f4441c0017a294efdf8ee9354b6becf3234aa7964f8e6eda8`
