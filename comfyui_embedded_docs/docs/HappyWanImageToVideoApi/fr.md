# HappyWan Image vers vidéo

Ce nœud génère une vidéo à partir d'une première image, d'une dernière image, ou des deux, à l'aide du modèle HappyWan. Connectez au moins l'une des deux images et décrivez le mouvement souhaité ; le nœud envoie la requête à l'API Wan et renvoie le clip finalisé accompagné de sa dernière image, afin que vous puissiez enchaîner d'autres plans à partir du point où la vidéo s'est terminée.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `modèle` | La variante du modèle HappyWan à utiliser. `happywan-prime` est la variante à plus haute fidélité et est facturée plus cher. | DYNAMIC_COMBO | Oui | `"happywan"`<br>`"happywan-prime"` |

### Entrées happywan et happywan-prime

Les deux variantes du modèle exposent le même ensemble de paramètres, à l'exception de `resolution` : `happywan-prime` propose également `"4K"` et `"4K HDR"`, et `"4K HDR"` produit une sortie HDR.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `first_frame` | L'image à partir de laquelle la vidéo commence. Connectez `first_frame`, `last_frame`, ou les deux ; le nœud échoue lorsqu'aucun des deux n'est connecté. | IMAGE | Non | Image unique, 240 à 8000 px par côté, rapport d'aspect jusqu'à 8:1 |
| `last_frame` | L'image sur laquelle la vidéo se termine. Connectez `first_frame`, `last_frame`, ou les deux. | IMAGE | Non | Image unique, 240 à 8000 px par côté, rapport d'aspect jusqu'à 8:1 |
| `prompt` | Décrit le mouvement et la scène. Peut être laissé vide. | STRING | Oui | Jusqu'à 25000 caractères |
| `resolution` | Résolution de sortie. (par défaut : `"720P"`) | COMBO | Oui | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Rapport d'aspect de sortie. Avec `"adaptive"`, la sortie conserve la forme de la première image, ou de la dernière image lorsqu'elle est la seule connectée ; les autres valeurs recadrent l'image. | COMBO | Oui | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Durée de sortie en secondes. Avec `"auto"`, le modèle choisit la longueur, jusqu'à 45 secondes. (par défaut : `"5"`) | COMBO | Oui | `"auto"`<br>`"2"` à `"45"` (secondes entières) |
| `audio` | Indique si la vidéo de sortie contient une piste audio. (par défaut : true) | BOOLEAN | Oui | true<br>false |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |
| `watermark` | Indique s'il faut ajouter un filigrane généré par IA au résultat. Option avancée. (par défaut : false) | BOOLEAN | Oui | true<br>false |

**Contraintes :**

- Au moins l'un des paramètres `first_frame` et `last_frame` doit être connecté, sinon le nœud lève une erreur.
- Chaque image connectée doit être une image unique, et non un lot, doit mesurer entre 240 et 8000 pixels sur chaque côté, et ne doit pas dépasser un rapport de 8:1 dans un sens ou dans l'autre.
- Lorsque `ratio` est défini sur `"adaptive"`, la sortie prend la forme de l'image connectée. Toute autre valeur recadre l'image selon ce rapport.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `video` | La vidéo générée. Inclut une piste audio lorsque `audio` est activé. | VIDEO |
| `dernière image` | La dernière image de la vidéo générée, utilisable comme première image d'un plan suivant. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/fr.md)

---
**Source fingerprint (SHA-256):** `23527e4ff2e46ecbc7bdb0d8bb25980d9b3806691bcf2c08998b0eec0e13b7bc`
