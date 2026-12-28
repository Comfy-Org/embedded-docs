# Édition vidéo Meta Muse

Meta Muse Video Edit modifie ou suit des vidéos existantes guidé par un prompt textuel, en utilisant le modèle Muse Video de Meta. Les images et clips audio de référence sont facultatifs, et le prompt peut faire référence aux entrées connectées comme @Video1, @Image1, @Audio1, etc.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Modèle à utiliser. | DYNAMIC_COMBO | Oui | `"muse-video-2.0"` |

La sélection d'un modèle dans la liste affiche les paramètres pris en charge par ce modèle. Le seul modèle disponible est `muse-video-2.0` ; ses paramètres sont listés ci-dessous.

### Entrées muse-video-2.0

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `reference_videos` | 1 à 5 vidéos à modifier ou à suivre. Nommez celle sur laquelle agir comme @Video1, @Video2, ... ; les vidéos que le prompt ne nomme pas sont toutes utilisées dans l'ordre. Facturé par seconde de vidéo d'entrée. Emplacement extensible : connectez les vidéos de `video_1` à `video_5`. | AUTOGROW | Oui | 1 à 5 vidéos |
| `reference_images` | Jusqu'à 20 images de référence. Une seule image est utilisée comme première image. Emplacement extensible : connectez les images de `image_1` à `image_20`. | AUTOGROW | Oui | Jusqu'à 20 images |
| `reference_audios` | Jusqu'à 5 clips audio de référence. Emplacement extensible : connectez les clips audio de `audio_1` à `audio_5`. | AUTOGROW | Oui | Jusqu'à 5 clips audio |
| `prompt` | Décrit la vidéo. Faites référence aux entrées connectées comme @Image1, @Video1, @Audio1, ..., numérotées dans l'ordre d'entrée (au moins 1 caractère). | STRING | Oui | Texte multiligne (au moins 1 caractère) |
| `ratio` | Rapport d'aspect de la vidéo de sortie. | COMBO | Oui | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Durée de la vidéo de sortie en secondes (par défaut : 10). | INT | Oui | 4 à 30 |
| `seed` | Graine permettant de déterminer si le nœud doit être réexécuté ; l'API n'a pas de graine, donc les résultats réels sont non déterministes quelle que soit cette valeur (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** Chaque vidéo d'entrée doit être à 24 fps, durer au moins 4 secondes, peser au maximum 50 Mo une fois encodée en MP4, et correspondre à l'une de ces tailles : 1280x720, 720x1280, 960x720, 720x960, 720x720 ou 1680x720. L'ensemble des vidéos d'entrée doit durer au maximum 30 secondes. Le prompt doit contenir au moins un caractère.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo modifiée ou générée avec l'audio. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoEditApi/fr.md)

---
**Source fingerprint (SHA-256):** `cc824af2ee7d98d903b56e68d0a739e193b4929b3e49739ef4604b95282a1cb6`
