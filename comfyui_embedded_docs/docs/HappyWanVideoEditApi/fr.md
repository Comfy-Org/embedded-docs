# HappyWan Video Edit

Ce nœud modifie une vidéo existante à l'aide d'instructions textuelles en utilisant le modèle HappyWan. Connectez le clip à modifier et décrivez la modification ; des images, vidéos et fichiers audio de référence peuvent être joints comme contexte supplémentaire et cités dans le prompt sous la forme `@Image1`, `@Video2` et `@Audio1`. La sortie conserve la durée et la forme de la vidéo d'entrée.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `model` | La variante du modèle HappyWan à utiliser. `happywan-prime` est la variante à plus haute fidélité et est facturée plus cher. | DYNAMIC_COMBO | Oui | `"happywan"`<br>`"happywan-prime"` |

### Entrées happywan et happywan-prime

Les deux variantes du modèle exposent le même ensemble de paramètres.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `video` | La vidéo à modifier. | VIDEO | Oui | 2 à 45 secondes, 24 à 60 ips, 240 à 4096 px par côté, au plus 8:1, max 100 Mo après encodage H.264 MP4 |
| `prompt` | Décrit la modification. La vidéo en cours de modification est `@Video1` ; faites référence aux autres médias connectés avec `@Image1`, `@Video2`, `@Audio1`. Peut rester vide. | STRING | Oui | Jusqu'à 25000 caractères |
| `resolution` | Résolution de sortie. (par défaut : `"720P"`) | COMBO | Oui | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `audio` | Indique si la vidéo de sortie contient une piste audio. (par défaut : true) | BOOLEAN | Oui | true<br>false |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |
| `watermark` | Indique s'il faut ajouter un filigrane généré par IA au résultat. Option avancée. (par défaut : false) | BOOLEAN | Oui | true<br>false |

### Entrées de référence

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `reference_images` | Emplacement extensible : connectez jusqu'à 50 images de référence. Les références sont numérotées de image1 à image50 dans l'ordre d'entrée. | IMAGE | Non | 0 à 50 images |
| `reference_videos` | Emplacement extensible : connectez jusqu'à 9 vidéos de référence supplémentaires. Elles sont numérotées de video2 à video10, car la vidéo modifiée utilise l'étiquette `@Video1`. | VIDEO | Non | 0 à 9 vidéos |
| `reference_audios` | Emplacement extensible : connectez jusqu'à 10 clips audio de référence. Les références sont numérotées de audio1 à audio10 dans l'ordre d'entrée. | AUDIO | Non | 0 à 10 clips audio |

**Contraintes :**

- La vidéo en cours de modification correspond toujours à `@Video1` dans le prompt, et les vidéos de référence supplémentaires commencent à `@Video2`.
- Chaque image de référence doit contenir exactement une image, et non un lot, doit mesurer au moins 240×240 pixels et ne doit pas présenter un rapport plus extrême que 8:1 dans un sens ou dans l'autre.
- Chaque vidéo de référence doit durer de 2 à 45 secondes, être à 24 à 60 ips, mesurer de 240 à 4096 pixels par côté et ne pas dépasser un rapport de 8:1 dans un sens ou dans l'autre. Le nœud la réencode en H.264 MP4 avant le téléversement, et cette copie encodée doit rester inférieure à 100 Mo ; ainsi, un fichier source de moins de 100 Mo peut tout de même être refusé. La durée cumulée de la vidéo modifiée et de toutes les vidéos de référence ne doit pas dépasser 45 secondes.
- Chaque clip audio de référence doit durer de 2 à 45 secondes, et la durée cumulée de tous les clips audio de référence ne doit pas dépasser 45 secondes.
- La sortie utilise le rapport d'aspect et la durée de la vidéo d'entrée ; aucun paramètre ne permet de modifier l'un ou l'autre.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `video` | La vidéo modifiée, avec la même durée et la même forme que l'entrée. | VIDEO |
| `last_frame` | La dernière image de la vidéo modifiée, utilisable comme première image d'un plan suivant. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/fr.md)

---
**Source fingerprint (SHA-256):** `91a200ba34695eb53fc4d30d92f216878abf0dbbfbb2a4544cd63cdc6e82e80b`
