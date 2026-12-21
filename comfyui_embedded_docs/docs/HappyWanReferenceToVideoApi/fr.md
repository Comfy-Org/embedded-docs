# HappyWan Référence vers vidéo

Ce nœud génère une vidéo à partir d'une invite texte ainsi que d'images, de vidéos et d'audio de référence facultatifs à l'aide du modèle HappyWan. Les médias de référence peuvent être combinés librement et mentionnés dans l'invite sous la forme `@Image1`, `@Video1` et `@Audio1`, afin que le modèle puisse transférer un personnage, un style ou une bande-son depuis vos références dans le nouveau clip.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `modèle` | Variante du modèle HappyWan à utiliser. `happywan-prime` est la variante à plus haute fidélité et son prix est plus élevé. | DYNAMIC_COMBO | Oui | `"happywan"`<br>`"happywan-prime"` |

### Entrées happywan et happywan-prime

Les deux variantes de modèle exposent le même ensemble de paramètres à l'exception de `resolution` : `happywan-prime` propose également `"4K"` et `"4K HDR"`, et `"4K HDR"` produit une sortie HDR.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `prompt` | Décrit la vidéo. Faites référence aux médias de référence connectés via `@Image1`, `@Video1`, `@Audio1`, numérotés par type dans l'ordre d'entrée. Peut être laissé vide. | STRING | Oui | Jusqu'à 25 000 caractères |
| `resolution` | Résolution de sortie. (par défaut : `"720P"`) | COMBO | Oui | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Format d'image de sortie. Avec `"adaptive"`, la forme de la sortie est dérivée des images et vidéos de référence connectées, et vaut 16:9 lorsqu'aucune n'est connectée ; les références audio seules ne modifient pas la forme. | COMBO | Oui | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Durée de sortie en secondes. Avec `"auto"`, le modèle choisit la longueur, jusqu'à 45 secondes. (par défaut : `"5"`) | COMBO | Oui | `"auto"`<br>`"2"` à `"45"` (secondes entières) |
| `audio` | Indique si la vidéo de sortie contient une piste audio. (par défaut : true) | BOOLEAN | Oui | true<br>false |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |
| `watermark` | Indique s'il faut ajouter un filigrane généré par IA au résultat. Option avancée. (par défaut : false) | BOOLEAN | Oui | true<br>false |

### Entrées de référence

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `reference_images` | Emplacement extensible : connectez jusqu'à 50 images de référence. Les références sont numérotées de image1 à image50 dans l'ordre d'entrée. | IMAGE | Non | 0 à 50 images |
| `reference_videos` | Emplacement extensible : connectez jusqu'à 10 vidéos de référence. Les références sont numérotées de video1 à video10 dans l'ordre d'entrée. | VIDEO | Non | 0 à 10 vidéos |
| `reference_audios` | Emplacement extensible : connectez jusqu'à 10 clips audio de référence. Les références sont numérotées de audio1 à audio10 dans l'ordre d'entrée. | AUDIO | Non | 0 à 10 clips audio |

**Contraintes :**

- Fournissez une invite ou au moins une entrée de référence, sinon le nœud génère une erreur.
- Les balises de référence dans l'invite doivent correspondre aux entrées connectées. Par exemple, `@Image1` est la première image de référence connectée et `@Video2` est la deuxième vidéo de référence connectée ; les balises sont numérotées séparément par type dans l'ordre d'entrée, et une balise qui pointe au-delà du nombre d'entrées connectées est rejetée.
- Chaque image de référence doit contenir exactement une image, et non un lot, doit être d'au moins 240×240 pixels et ne doit pas dépasser un rapport de 8:1 dans un sens ou dans l'autre.
- Chaque vidéo de référence doit durer de 2 à 45 secondes, avoir une fréquence de 24 à 60 ips, mesurer de 240 à 4096 pixels sur chaque côté et ne pas dépasser un rapport de 8:1 dans un sens ou dans l'autre. Le nœud la ré-encode en H.264 MP4 avant l'envoi, et cette copie encodée doit rester sous 200 Mo ; un fichier source de moins de 200 Mo peut donc tout de même être rejeté. La durée combinée de toutes les vidéos de référence ne doit pas dépasser 45 secondes. Les vidéos HDR (HDR ou HDR PQ) ne sont pas acceptées ; connectez une vidéo SDR.
- Chaque clip audio de référence doit durer de 2 à 45 secondes, et la durée combinée de tous les clips audio de référence ne doit pas dépasser 45 secondes.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `video` | La vidéo générée. Inclut une piste audio lorsque `audio` est activé. | VIDEO |
| `dernière_image` | La dernière image de la vidéo générée, utilisable comme première image d'un plan suivant. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanReferenceToVideoApi/fr.md)

---
**Source fingerprint (SHA-256):** `83789b49acec94bb46b7e6ecda7e89f638ed568d5c2cfa48576a0f96b57afbf3`
