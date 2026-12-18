# Édition vidéo HappyWan

Ce nœud modifie une vidéo existante avec des instructions textuelles à l'aide du modèle HappyWan. Connectez le clip à éditer et décrivez la modification ; des images, vidéos et audios de référence peuvent être joints comme contexte supplémentaire et cités dans le prompt sous la forme `@Image1`, `@Video2` et `@Audio1`. La sortie conserve la durée et la géométrie de la vidéo d'entrée.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `modèle` | La variante du modèle HappyWan à utiliser. `happywan-prime` est la variante à plus haute fidélité et est facturée plus cher. | DYNAMIC_COMBO | Oui | `"happywan"`<br>`"happywan-prime"` |

### Entrées happywan et happywan-prime

Les deux variantes du modèle exposent le même ensemble de paramètres, à l'exception de `resolution` : `happywan-prime` propose également `"4K"` et `"4K HDR"`, et `"4K HDR"` produit une sortie HDR.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `video` | La vidéo à éditer. | VIDEO | Oui | 2 à 45 secondes, 24 à 60 fps, 240 à 4096 px par côté, au plus 8:1, max 200 Mo après encodage H.264 MP4 |
| `prompt` | Décrit la modification. La vidéo en cours d'édition est `@Video1` ; faites référence aux autres médias connectés sous la forme `@Image1`, `@Video2`, `@Audio1`. Peut rester vide. | STRING | Oui | Jusqu'à 25000 caractères |
| `resolution` | Résolution de sortie. (par défaut : `"720P"`) | COMBO | Oui | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `audio` | Indique si la vidéo de sortie contient une piste audio. (par défaut : true) | BOOLEAN | Oui | true<br>false |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |
| `watermark` | Indique s'il faut ajouter un filigrane généré par IA au résultat. Option avancée. (par défaut : false) | BOOLEAN | Oui | true<br>false |

### Entrées de référence

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `reference_images` | Emplacement extensible : connectez jusqu'à 50 images de référence. Les références sont numérotées de image1 à image50 dans l'ordre d'entrée. | IMAGE | Non | 0 à 50 images |
| `reference_videos` | Emplacement extensible : connectez jusqu'à 9 vidéos de référence supplémentaires. Elles sont numérotées de video2 à video10, car la vidéo éditée porte la balise `@Video1`. | VIDEO | Non | 0 à 9 vidéos |
| `reference_audios` | Emplacement extensible : connectez jusqu'à 10 clips audio de référence. Les références sont numérotées de audio1 à audio10 dans l'ordre d'entrée. | AUDIO | Non | 0 à 10 clips audio |

**Contraintes :**

- La vidéo en cours d'édition est toujours `@Video1` dans le prompt, et les vidéos de référence supplémentaires commencent à `@Video2`.
- Chaque image de référence doit contenir exactement une image, pas un lot, doit mesurer au moins 240×240 pixels et ne doit pas présenter un rapport plus extrême que 8:1 dans un sens ou dans l'autre.
- Chaque vidéo de référence doit durer de 2 à 45 secondes, être à 24 à 60 fps, mesurer de 240 à 4096 pixels sur chaque côté et ne pas présenter un rapport plus extrême que 8:1 dans un sens ou dans l'autre. Le nœud la réencode en H.264 MP4 avant l'envoi, et cette copie encodée doit rester sous 200 Mo ; un fichier source de moins de 200 Mo peut donc tout de même être rejeté. La durée totale de la vidéo éditée et de toutes les vidéos de référence ne doit pas dépasser 45 secondes. Les vidéos HDR (HDR ou HDR PQ) ne sont pas acceptées ; connectez des vidéos SDR.
- Chaque clip audio de référence doit durer de 2 à 45 secondes, et la durée totale de tous les clips audio de référence ne doit pas dépasser 45 secondes.
- La sortie utilise le rapport d'aspect et la durée de la vidéo d'entrée ; aucun paramètre ne permet de modifier l'un ou l'autre.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `video` | La vidéo éditée, avec la même durée et la même géométrie que l'entrée. | VIDEO |
| `dernière_image` | La dernière image de la vidéo éditée, utilisable comme première image d'un plan suivant. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/fr.md)

---
**Source fingerprint (SHA-256):** `1ed4e3b6e138d05d63977008a19964f2496dcadfc44304d17b3f5d5203426b37`
