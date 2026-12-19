# ByteDance Seedance 2.0 Première-Dernière-Image vers Vidéo

Ce nœud génère une vidéo à partir d'une image de début requise et d'une image de fin facultative en utilisant les modèles ByteDance Seedance. Vous décrivez la vidéo avec un prompt textuel ; l'image de début guide le début de la vidéo et l'image de fin guide la fin. Il prend en charge Seedance 2.6, Seedance 2.5 et la famille Seedance 2.0 (Seedance 2.0, Seedance 2.0 Fast et Seedance 2.0 Mini). La sélection du modèle `Seedance 2.5 Draft` génère à la place un aperçu rapide en 480p ; connectez le `draft_task_id` résultant au nœud ByteDance Seedance 2.5 Draft to Final Video pour générer le rendu final en 1080p ou 4k.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Seedance 2.6 pour le modèle le plus récent, vidéos de 720p à 4k jusqu'à 30 secondes ; Seedance 2.5 pour des vidéos de 480p à 4k jusqu'à 30 secondes ; Seedance 2.5 Draft pour un aperçu rapide en 480p dont la sortie `draft_task_id` effectue le rendu final en 1080p ou 4k dans le nœud ByteDance Seedance 2.5 Draft to Final Video ; Seedance 2.5 Flash pour des vidéos en 480p et 720p jusqu'à 30 secondes ; Seedance 2.0 pour une qualité maximale et du 4k ; Fast pour l'optimisation de la vitesse ; Mini pour la génération la plus rapide et la moins coûteuse. La sélection d'un modèle révèle ci-dessous les entrées spécifiques à ce modèle. | DYNAMIC_COMBO | Oui | `"Seedance 2.6"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `première image` | Image de début pour la vidéo. | IMAGE | Non | - |
| `dernière image` | Image de fin pour la vidéo. | IMAGE | Non | - |
| `first_frame_asset_id` | asset_id Seedance à utiliser comme image de début. Mutuellement exclusif avec l'entrée image `first_frame`. La valeur par défaut est une chaîne vide. | STRING | Non | - |
| `last_frame_asset_id` | asset_id Seedance à utiliser comme image de fin. Mutuellement exclusif avec l'entrée image `last_frame`. La valeur par défaut est une chaîne vide. | STRING | Non | - |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. La valeur par défaut est 0. | INT | Oui | 0 à 2147483647 |
| `filigrane` | Indique s'il faut ajouter un filigrane à la vidéo. La valeur par défaut est False. | BOOLEAN | Oui | False<br>True |

### Entrées Seedance 2.6

Ces entrées apparaissent lorsque `Seedance 2.6` est sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. | STRING | Oui | - |
| `resolution` | Résolution de la vidéo de sortie. Utilisez exactement la valeur en minuscules `"4k"` pour un rendu en 4k. La valeur par défaut est 720p. | COMBO | Oui | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Durée de la vidéo de sortie en secondes (4-30). La valeur par défaut est 5. | INT | Oui | 4 à 30 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. La valeur par défaut est True. | BOOLEAN | Oui | False<br>True |
| `output_format` | Format de conteneur de la vidéo de sortie. La valeur par défaut est mp4. | COMBO | Oui | `"mp4"` |

### Entrées Seedance 2.5

Ces entrées apparaissent lorsque `Seedance 2.5` est sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. | STRING | Oui | - |
| `resolution` | Résolution de la vidéo de sortie. La valeur par défaut est 720p. Utilisez exactement la valeur en minuscules `"4k"` pour un rendu en 4k. Le modèle Seedance 2.5 Draft ne produit que du 480p ; pour obtenir du 4k, effectuez le rendu final du brouillon avec le nœud ByteDance Seedance 2.5 Draft to Final Video et définissez le `resolution` de ce nœud sur `"4k"` (sa valeur par défaut est `"1080p"`). Si vous réexécutez le brouillon, réglez d'abord son contrôle de graine sur fixe (ou collez le `draft_task_id` du brouillon que vous avez examiné dans ce nœud) ; sinon, la réexécution crée un nouveau brouillon et le rendu final ne correspondra pas à celui que vous avez examiné. | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Durée de la vidéo de sortie en secondes (4-30). La valeur par défaut est 5. | INT | Oui | 4 à 30 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. La valeur par défaut est True. | BOOLEAN | Oui | False<br>True |
| `output_format` | Format de conteneur de la vidéo de sortie. La valeur par défaut est mp4. | COMBO | Oui | `"mp4"` |

### Entrées Seedance 2.5 Draft

Ces entrées apparaissent lorsque `Seedance 2.5 Draft` est sélectionné. L'ensemble des paramètres correspond à Seedance 2.5 ci-dessus, sauf que `resolution` ne propose que `"480p"` (par défaut `"480p"`).

### Entrées Seedance 2.5 Flash

Ces entrées apparaissent lorsque `Seedance 2.5 Flash` est sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. | STRING | Oui | - |
| `resolution` | Résolution de la vidéo de sortie. (par défaut : `"720p"`) | COMBO | Oui | `"480p"`<br>`"720p"` |
| `duration` | Durée de la vidéo de sortie en secondes (4-30). La valeur par défaut est 5. | INT | Oui | 4 à 30 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. La valeur par défaut est True. | BOOLEAN | Oui | False<br>True |
| `output_format` | Format de conteneur de la vidéo de sortie. La valeur par défaut est mp4. | COMBO | Oui | `"mp4"` |

### Entrées Seedance 2.0

Ces entrées apparaissent lorsque `Seedance 2.0` est sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. | STRING | Oui | - |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Rapport d'aspect de la vidéo de sortie. La valeur par défaut est `adaptive`, qui utilise le rapport pris en charge le plus proche du rapport d'aspect de l'image d'entrée. | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durée de la vidéo de sortie en secondes (4-15). La valeur par défaut est 7. | INT | Oui | 4 à 15 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. La valeur par défaut est True. | BOOLEAN | Oui | False<br>True |

### Entrées Seedance 2.0 Fast et Seedance 2.0 Mini

Partagées par `Seedance 2.0 Fast` et `Seedance 2.0 Mini`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. | STRING | Oui | - |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | `"480p"`<br>`"720p"` |
| `ratio` | Rapport d'aspect de la vidéo de sortie. La valeur par défaut est `adaptive`, qui utilise le rapport pris en charge le plus proche du rapport d'aspect de l'image d'entrée. | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durée de la vidéo de sortie en secondes (4-15). La valeur par défaut est 7. | INT | Oui | 4 à 15 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. La valeur par défaut est True. | BOOLEAN | Oui | False<br>True |

**Contraintes des paramètres**

- Vous devez fournir l'image de début soit sous forme d'image `first_frame`, soit sous forme de `first_frame_asset_id`. Fournir les deux lève une erreur ; ne fournir ni l'un ni l'autre lève également une erreur.
- Les entrées `last_frame` et `last_frame_asset_id` sont facultatives, mais vous ne pouvez pas fournir les deux pour la même image.
- Les ID d'asset doivent référencer des assets Seedance Image existants et actifs.
- L'entrée `prompt` est requise et ne peut pas être vide.
- Chaque exécution renvoie son ID de tâche sous la forme `draft_task_id`, mais seul l'ID d'une exécution `Seedance 2.5 Draft` peut être rendu par le nœud ByteDance Seedance 2.5 Draft to Final Video. Avec tout autre modèle, la sortie doit être laissée non connectée, sinon l'exécution échoue.
- Avec `Seedance 2.6`, `Seedance 2.5` et `Seedance 2.5 Flash`, le rapport d'aspect de sortie est toujours adaptatif et suit le rapport d'aspect propre à l'image de début ; aucune entrée `ratio` n'est donc affichée.
- Avec les modèles de la famille Seedance 2.0 et des images de début/fin locales, les images sont recadrées au centre et redimensionnées à la résolution et au rapport de sortie cibles avant la génération. Lorsque `ratio` vaut `adaptive`, le rapport pris en charge le plus proche de l'image d'entrée est utilisé.
- Les images de début/fin locales sont validées pour le rapport d'aspect et les dimensions pris en charge ; les images surdimensionnées sont réduites.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `output` | La vidéo générée. | VIDEO |
| `draft_task_id` | ID de tâche renvoyé par l'exécution. Seule une exécution `Seedance 2.5 Draft` produit un brouillon que le nœud ByteDance Seedance 2.5 Draft to Final Video peut rendre ; avec tout autre modèle, la sortie doit être laissée non connectée, sinon l'exécution échoue. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2FirstLastFrameNode/fr.md)

---
**Source fingerprint (SHA-256):** `7cce2ffff83293c8014b2365d66734314112f9d47f0d6da6dea372b11cde0602`
