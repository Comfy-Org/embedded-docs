# Extension vidéo HappyWan

Ce nœud prolonge une vidéo vers l'avant ou vers l'arrière à l'aide du modèle HappyWan. Connectez le clip et décrivez ce qui se passe ensuite, ou ce qui s'est passé avant, et le nœud renvoie uniquement la partie nouvellement générée. Joignez la partie originale et la nouvelle partie avec le nœud Concatenate Video pour obtenir un clip plus long.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `modèle` | Variante du modèle HappyWan à utiliser. `happywan-prime` est la variante à fidélité supérieure et son prix est plus élevé. | DYNAMIC_COMBO | Oui | `"happywan"`<br>`"happywan-prime"` |

### Entrées happywan et happywan-prime

Les deux variantes du modèle exposent le même ensemble de paramètres, à l'exception de `resolution` : `happywan-prime` propose également `"4K"` et `"4K HDR"`, et `"4K HDR"` génère une sortie HDR.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `video` | Vidéo à prolonger. Rédigez le prompt comme une continuation de ce clip. | VIDEO | Oui | 2 à 45 secondes, 24 à 60 ips, 240 à 4096 px par côté, au plus 8:1, max 200 Mo après encodage H.264 MP4 |
| `prompt` | Décrit ce qui se passe après la vidéo. Pour prolonger vers l'arrière, décrivez ce qui se passe avant, par exemple « Avant ce clip, ... ». Peut être laissé vide. | STRING | Oui | Jusqu'à 25000 caractères |
| `resolution` | Résolution de sortie. (par défaut : `"720P"`) | COMBO | Oui | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `duration` | Durée de la nouvelle partie en secondes. Avec `"auto"`, le modèle choisit la longueur, jusqu'à 45 secondes. (par défaut : `"5"`) | COMBO | Oui | `"auto"`<br>`"2"` à `"45"` (secondes entières) |
| `audio` | Indique si la vidéo de sortie contient une piste audio. (par défaut : true) | BOOLEAN | Oui | true<br>false |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |
| `watermark` | Indique s'il faut ajouter un filigrane généré par IA au résultat. Option avancée. (par défaut : false) | BOOLEAN | Oui | true<br>false |

**Contraintes :**

- La vidéo d'entrée doit durer de 2 à 45 secondes, être à 24 à 60 ips, mesurer de 240 à 4096 pixels par côté et avoir un rapport maximal de 8:1 dans un sens ou dans l'autre. Le nœud la réencode en H.264 MP4 avant l'envoi, et cette copie encodée doit rester sous 200 Mo ; un fichier source de moins de 200 Mo peut donc tout de même être rejeté. Les vidéos HDR (HDR ou HDR PQ) ne sont pas acceptées ; connectez une vidéo SDR.
- La sortie contient uniquement la nouvelle partie ; la vidéo source n'est pas incluse. Utilisez Concatenate Video pour joindre les deux.
- La sortie conserve le rapport d'aspect de la vidéo d'entrée et sa durée correspond à la valeur `duration` que vous sélectionnez.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `video` | La continuation nouvellement générée. N'inclut pas la vidéo d'entrée. | VIDEO |
| `dernière_image` | La dernière image de la continuation, utilisable comme première image d'un plan suivant. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/fr.md)

---
**Source fingerprint (SHA-256):** `0b718a4335db41e192ea022a1f248beb4c82e7eac56428ab9be6127aa138923b`
