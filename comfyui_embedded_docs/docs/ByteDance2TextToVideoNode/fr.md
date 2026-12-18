# ByteDance Seedance 2.0 Texte vers Vidéo

Ce nœud génère une vidéo à partir d'un prompt textuel en utilisant les modèles Seedance 2.6, 2.5 ou 2.0 de ByteDance. Il envoie le prompt au modèle sélectionné, attend la fin du traitement de la vidéo et renvoie le fichier vidéo résultant. La sélection du modèle `Seedance 2.5 Draft` produit à la place un aperçu rapide en 480p ; connectez le `draft_task_id` obtenu au nœud ByteDance Seedance 2.5 Draft to Final Video pour effectuer le rendu final en 1080p ou 4k.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Le modèle Seedance à utiliser pour la génération vidéo. Seedance 2.6 est le modèle le plus récent, prenant en charge les vidéos de 720p à 4k jusqu'à 30 secondes et une sortie mp4 ; Seedance 2.5 prend en charge les vidéos de 480p à 4k jusqu'à 30 secondes et une sortie mp4 ; Seedance 2.5 Draft produit un aperçu rapide en 480p dont la sortie `draft_task_id` permet d'effectuer le rendu final en 1080p ou 4k dans le nœud ByteDance Seedance 2.5 Draft to Final Video ; Seedance 2.5 Flash pour les vidéos 480p et 720p jusqu'à 30 secondes ; Seedance 2.0 est destiné à une qualité maximale et à la 4k ; Seedance 2.0 Fast est optimisé pour la vitesse ; Seedance 2.0 Mini est destiné à la génération la plus rapide et la moins coûteuse. La sélection d'un modèle fait apparaître des entrées supplémentaires pour le prompt, la résolution, le format d'image, la durée et la génération audio. | DYNAMIC_COMBO | Oui | `"Seedance 2.6"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `seed` | Contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 0) | INT | Non | 0 à 2147483647 |
| `filigrane` | Indique s'il faut ajouter un filigrane à la vidéo. (par défaut : False) Il s'agit d'un paramètre avancé. | BOOLEAN | Non | True / False |

### Entrées Seedance 2.6

Ces entrées apparaissent lorsque `Seedance 2.6` est sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. | STRING | Oui | — |
| `resolution` | Résolution de la vidéo de sortie. Utilisez la valeur exacte en minuscules `"4k"` pour effectuer le rendu en 4k. (par défaut : `"720p"`) | COMBO | Oui | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Format d'image de la vidéo de sortie. (par défaut : `"16:9"`) | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durée de la vidéo de sortie en secondes. (par défaut : 5) | INT | Oui | 4 à 30 |
| `generate_audio` | Active la génération audio pour la vidéo de sortie. (par défaut : True) | BOOLEAN | Oui | True / False |
| `output_format` | Format de conteneur de la vidéo de sortie. (par défaut : `"mp4"`) | COMBO | Oui | `"mp4"` |

### Entrées Seedance 2.5

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. | STRING | Oui | — |
| `resolution` | Résolution de la vidéo de sortie. Utilisez la valeur exacte en minuscules `"4k"` pour effectuer le rendu en 4k. Le modèle Seedance 2.5 Draft ne produit que du 480p ; pour obtenir de la 4k, effectuez le rendu final du brouillon avec le nœud ByteDance Seedance 2.5 Draft to Final Video et définissez le paramètre `resolution` de ce nœud sur `"4k"` (sa valeur par défaut est `"1080p"`). Si vous réexécutez le Draft, réglez d'abord son contrôle de graine sur fixe (ou collez le `draft_task_id` du brouillon que vous avez examiné dans ce nœud) ; sinon, la réexécution crée un nouveau brouillon et le rendu final ne correspondra pas à celui que vous avez examiné. (par défaut : `"720p"`) | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Format d'image de la vidéo de sortie. (par défaut : `"16:9"`) | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durée de la vidéo de sortie en secondes. (par défaut : 5) | INT | Oui | 4 à 30 |
| `generate_audio` | Active la génération audio pour la vidéo de sortie. (par défaut : True) | BOOLEAN | Oui | True / False |
| `output_format` | Format de conteneur de la vidéo de sortie. (par défaut : `"mp4"`) | COMBO | Oui | `"mp4"` |

### Entrées Seedance 2.5 Draft

Ces entrées apparaissent lorsque `Seedance 2.5 Draft` est sélectionné. L'ensemble des paramètres correspond à celui de Seedance 2.5 ci-dessus, à l'exception de `resolution`, qui ne propose que `"480p"` (par défaut `"480p"`).

### Entrées Seedance 2.5 Flash

Ces entrées apparaissent lorsque `Seedance 2.5 Flash` est sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. | STRING | Oui | — |
| `resolution` | Résolution de la vidéo de sortie. (par défaut : `"720p"`) | COMBO | Oui | `"480p"`<br>`"720p"` |
| `ratio` | Format d'image de la vidéo de sortie. (par défaut : `"16:9"`) | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durée de la vidéo de sortie en secondes. (par défaut : 5) | INT | Oui | 4 à 30 |
| `generate_audio` | Active la génération audio pour la vidéo de sortie. (par défaut : True) | BOOLEAN | Oui | True / False |
| `output_format` | Format de conteneur de la vidéo de sortie. (par défaut : `"mp4"`) | COMBO | Oui | `"mp4"` |

### Entrées Seedance 2.0

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération vidéo. | STRING | Oui | — |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Format d'image de la vidéo de sortie. (par défaut : `"16:9"`) | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durée de la vidéo de sortie en secondes. (par défaut : 7) | INT | Oui | 4 à 15 |
| `generate_audio` | Active la génération audio pour la vidéo de sortie. (par défaut : True) | BOOLEAN | Oui | True / False |

### Entrées Seedance 2.0 Fast et Seedance 2.0 Mini

Partagées par Seedance 2.0 Fast et Seedance 2.0 Mini ; les deux modèles exposent les mêmes paramètres.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération vidéo. | STRING | Oui | — |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | `"480p"`<br>`"720p"` |
| `ratio` | Format d'image de la vidéo de sortie. (par défaut : `"16:9"`) | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durée de la vidéo de sortie en secondes. (par défaut : 7) | INT | Oui | 4 à 15 |
| `generate_audio` | Active la génération audio pour la vidéo de sortie. (par défaut : True) | BOOLEAN | Oui | True / False |

**Remarque :** Le sélecteur `model` est dynamique ; les entrées affichées sous chaque section de modèle apparaissent lorsque ce modèle est sélectionné. Le prompt doit contenir au moins 1 caractère après suppression des espaces. Les limites de résolution et de durée dépendent du modèle sélectionné : Seedance 2.5 prend en charge 480p/720p/1080p/4k et 4 à 30 secondes, Seedance 2.0 prend en charge 480p/720p/1080p/4k et 4 à 15 secondes, tandis que Seedance 2.0 Fast et Seedance 2.0 Mini ne prennent en charge que 480p/720p et 4 à 15 secondes ; Seedance 2.5 Draft ne prend en charge que le 480p et 4 à 30 secondes. Seedance 2.5 Flash prend en charge 480p/720p et 4 à 30 secondes. Seedance 2.6 prend en charge 720p/1080p/4k et 4 à 30 secondes. Chaque exécution renvoie son ID de tâche sous la forme `draft_task_id`, mais seul l'ID d'une exécution `Seedance 2.5 Draft` peut être rendu par le nœud ByteDance Seedance 2.5 Draft to Final Video ; avec tout autre modèle, cette sortie doit donc rester non connectée, sinon l'exécution échoue. La valeur `seed` contrôle uniquement si le nœud est réexécuté ; elle ne rend pas les résultats déterministes.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le fichier vidéo généré. | VIDEO |
| `draft_task_id` | ID de tâche renvoyé par l'exécution. Seule une exécution `Seedance 2.5 Draft` produit un brouillon que le nœud ByteDance Seedance 2.5 Draft to Final Video peut rendre ; avec tout autre modèle, cette sortie doit rester non connectée, sinon l'exécution échoue. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2TextToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `9087d700dbff89899e6cbf1eb3905d9687ec415636da8d11b1f4a2051be7e44b`
