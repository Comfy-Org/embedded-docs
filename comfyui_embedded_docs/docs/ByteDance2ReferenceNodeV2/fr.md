# ByteDance Seedance 2.5 Référence vers vidéo

ByteDance Seedance 2.5 Reference to Video génère, modifie ou prolonge des vidéos à l'aide des modèles ByteDance Seedance (Seedance 2.6, 2.5, 2.5 Draft, 2.0, 2.0 Fast et 2.0 Mini), guidé par un prompt textuel et, en option, des images, vidéos, audios ou assets de bibliothèque déjà téléversés comme références. Il téléverse les références, soumet une tâche de génération, attend sa fin et renvoie le fichier vidéo final. Sélectionner `Seedance 2.5 Draft` produit à la place un aperçu rapide en 480p ; connectez le `draft_task_id` obtenu au nœud ByteDance Seedance 2.5 Draft to Final Video pour rendre le final en 1080p ou 4k.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model` | Sélecteur de modèle. Seedance 2.6 pour le modèle le plus récent, vidéos de 720p à 4k jusqu'à 30 secondes ; Seedance 2.5 pour des vidéos de 480p à 4k jusqu'à 30 secondes ; Seedance 2.5 Draft pour un aperçu rapide en 480p dont la sortie `draft_task_id` permet de rendre le final en 1080p ou 4k dans le nœud ByteDance Seedance 2.5 Draft to Final Video ; Seedance 2.5 Flash pour des vidéos 480p et 720p jusqu'à 30 secondes ; Seedance 2.0 pour une qualité maximale et la 4k ; Fast pour optimiser la vitesse ; Mini pour la génération la plus rapide et la moins coûteuse. La sélection d'un modèle modifie les widgets d'entrée affichés ci-dessous. | DYNAMIC_COMBO | Oui | "Seedance 2.6"<br>"Seedance 2.5"<br>"Seedance 2.5 Draft"<br>"Seedance 2.5 Flash"<br>"Seedance 2.0"<br>"Seedance 2.0 Fast"<br>"Seedance 2.0 Mini" |
| `seed` | La seed contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la seed. Par défaut : 0. | INT | Oui | 0 à 2147483647 |
| `watermark` | Ajouter ou non un filigrane à la vidéo. Par défaut : False. Paramètre avancé. | BOOLEAN | Oui | true<br>false |

### Entrées Seedance 2.6

Ces entrées apparaissent lorsque `model` est défini sur "Seedance 2.6".

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. Par défaut : chaîne vide. | STRING | Oui | Texte multiligne |
| `resolution` | Résolution de la vidéo de sortie. Par défaut : 720p. Utilisez la valeur exacte en minuscules `"4k"` pour rendre en 4k. | COMBO | Oui | "720p"<br>"1080p"<br>"4k" |
| `ratio` | Rapport d'aspect de la vidéo de sortie. Par défaut : 16:9. | COMBO | Oui | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durée de la vidéo de sortie en secondes (4-30). Par défaut : 5. | INT | Oui | 4 à 30 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. Par défaut : True. | BOOLEAN | Oui | true<br>false |
| `task_type` | Ce qu'il faut faire avec les médias de référence. Toutes les valeurs sauf auto sont validées lors de la soumission de la tâche ; les paramètres incompatibles échouent donc avant le début de la génération.<br>auto : le modèle déduit la tâche à partir du prompt et des entrées, et les paramètres en conflit avec son interprétation n'échouent qu'après le début de la génération.<br>reference : générer une nouvelle vidéo guidée par les images, vidéos et audios de référence.<br>edit : modifier une vidéo de référence connectée (ajouter, supprimer, remplacer) ; la sortie conserve la durée et le rapport d'aspect de la séquence source, et les widgets `duration` et `ratio` sont ignorés.<br>extend : prolonger une vidéo de référence connectée vers l'avant ou l'arrière ; le prompt doit dire "extend forward", "extend backward" ou "continue" ; le rapport d'aspect suit la séquence source et la sortie ne contient que le segment nouvellement généré de la durée que vous avez définie, pas la séquence source. Par défaut : auto. | COMBO | Oui | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Format de conteneur de la vidéo de sortie. Par défaut : mp4. | COMBO | Oui | "mp4" |

### Entrées Seedance 2.5

Ces entrées apparaissent lorsque `model` est défini sur "Seedance 2.5".

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. Par défaut : chaîne vide. | STRING | Oui | Texte multiligne |
| `resolution` | Résolution de la vidéo de sortie. Par défaut : 720p. Utilisez la valeur exacte en minuscules `"4k"` pour rendre en 4k. Le modèle Seedance 2.5 Draft ne rend qu'en 480p ; pour obtenir la 4k, rendez le final du draft avec le nœud ByteDance Seedance 2.5 Draft to Final Video et définissez la `resolution` de ce nœud sur `"4k"` (sa valeur par défaut est `"1080p"`). Si vous réexécutez le Draft, réglez d'abord son contrôle de seed sur fixe (ou collez le `draft_task_id` du draft que vous avez vérifié dans ce nœud) ; sinon, la réexécution crée un nouveau draft et le final ne correspondra pas à celui que vous avez vérifié. | COMBO | Oui | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Rapport d'aspect de la vidéo de sortie. Par défaut : 16:9. | COMBO | Oui | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durée de la vidéo de sortie en secondes (4-30). Par défaut : 5. | INT | Oui | 4 à 30 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. Par défaut : True. | BOOLEAN | Oui | true<br>false |
| `task_type` | Ce qu'il faut faire avec les médias de référence. Toutes les valeurs sauf auto sont validées lors de la soumission de la tâche ; les paramètres incompatibles échouent donc avant le début de la génération.<br>auto : le modèle déduit la tâche à partir du prompt et des entrées, et les paramètres en conflit avec son interprétation n'échouent qu'après le début de la génération.<br>reference : générer une nouvelle vidéo guidée par les images, vidéos et audios de référence.<br>edit : modifier une vidéo de référence connectée (ajouter, supprimer, remplacer) ; la sortie conserve la durée et le rapport d'aspect de la séquence source, et les widgets `duration` et `ratio` sont ignorés.<br>extend : prolonger une vidéo de référence connectée vers l'avant ou l'arrière ; le prompt doit dire "extend forward", "extend backward" ou "continue" ; le rapport d'aspect suit la séquence source et la sortie ne contient que le segment nouvellement généré de la durée que vous avez définie, pas la séquence source. Par défaut : auto. | COMBO | Oui | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Format de conteneur de la vidéo de sortie. Par défaut : mp4. | COMBO | Oui | "mp4" |

### Entrées Seedance 2.5 Draft

Ces entrées apparaissent lorsque `model` est défini sur "Seedance 2.5 Draft". L'ensemble des paramètres correspond à celui de Seedance 2.5 ci-dessus, sauf que `resolution` ne propose que `"480p"` (par défaut `"480p"`).

### Entrées Seedance 2.5 Flash

Ces entrées apparaissent lorsque `model` est défini sur "Seedance 2.5 Flash".

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Placez les répliques parlées entre guillemets doubles pour orienter le dialogue généré. Par défaut : chaîne vide. | STRING | Oui | Texte multiligne |
| `resolution` | Résolution de la vidéo de sortie. (par défaut : `"720p"`) | COMBO | Oui | "480p"<br>"720p" |
| `ratio` | Rapport d'aspect de la vidéo de sortie. Par défaut : 16:9. | COMBO | Oui | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durée de la vidéo de sortie en secondes (4-30). Par défaut : 5. | INT | Oui | 4 à 30 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. Par défaut : True. | BOOLEAN | Oui | true<br>false |
| `task_type` | Ce qu'il faut faire avec les médias de référence. Toutes les valeurs sauf auto sont validées lors de la soumission de la tâche ; les paramètres incompatibles échouent donc avant le début de la génération.<br>auto : le modèle déduit la tâche à partir du prompt et des entrées, et les paramètres en conflit avec son interprétation n'échouent qu'après le début de la génération.<br>reference : générer une nouvelle vidéo guidée par les images, vidéos et audios de référence.<br>edit : modifier une vidéo de référence connectée (ajouter, supprimer, remplacer) ; la sortie conserve la durée et le rapport d'aspect de la séquence source, et les widgets `duration` et `ratio` sont ignorés.<br>extend : prolonger une vidéo de référence connectée vers l'avant ou l'arrière ; le prompt doit dire "extend forward", "extend backward" ou "continue" ; le rapport d'aspect suit la séquence source et la sortie ne contient que le segment nouvellement généré de la durée que vous avez définie, pas la séquence source. Par défaut : auto. | COMBO | Oui | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Format de conteneur de la vidéo de sortie. Par défaut : mp4. | COMBO | Oui | "mp4" |

### Entrées Seedance 2.0

Ces entrées apparaissent lorsque `model` est défini sur "Seedance 2.0".

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Par défaut : chaîne vide. | STRING | Oui | Texte multiligne |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Rapport d'aspect de la vidéo de sortie. Par défaut : adaptive. | COMBO | Oui | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durée de la vidéo de sortie en secondes (4-15). Par défaut : 7. | INT | Oui | 4 à 15 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. Par défaut : True. | BOOLEAN | Oui | true<br>false |

### Entrées Seedance 2.0 Fast et Seedance 2.0 Mini

Ces entrées apparaissent lorsque `model` est défini sur "Seedance 2.0 Fast" ou "Seedance 2.0 Mini". Les deux modèles partagent le même ensemble d'entrées.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour la génération de vidéo. Par défaut : chaîne vide. | STRING | Oui | Texte multiligne |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | "480p"<br>"720p" |
| `ratio` | Rapport d'aspect de la vidéo de sortie. Par défaut : adaptive. | COMBO | Oui | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durée de la vidéo de sortie en secondes (4-15). Par défaut : 7. | INT | Oui | 4 à 15 |
| `generate_audio` | Activer la génération audio pour la vidéo de sortie. Par défaut : True. | BOOLEAN | Oui | true<br>false |

### Entrées de référence

Ces emplacements de référence extensibles sont disponibles pour tous les modèles. Le nombre maximal d'emplacements varie selon le modèle : Seedance 2.6 et Seedance 2.5 prennent en charge jusqu'à 30 images, 10 vidéos, 10 audios et 30 assets ; Seedance 2.5 Flash prend en charge jusqu'à 10 images, 5 vidéos, 5 audios et 10 assets ; Seedance 2.0, 2.0 Fast et 2.0 Mini prennent en charge jusqu'à 9 images, 3 vidéos, 3 audios et 9 assets. Seedance 2.5 Draft partage les limites de Seedance 2.5.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `reference_images` | Emplacement extensible : connectez 1..N images de référence qui guident la sortie. La limite de nombre dépend du modèle (voir sections des modèles). Les images sont validées pour leur rapport d'aspect (0.4 à 2.5) et automatiquement réduites à une taille maximale de 6000 pixels sur le plus grand côté. | IMAGE | Non | 1..9 emplacements (famille Seedance 2.0)<br>1..30 emplacements (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 emplacements (Seedance 2.5 Flash) |
| `reference_videos` | Emplacement extensible : connectez 1..N vidéos de référence. La limite de nombre dépend du modèle (voir sections des modèles). Chaque vidéo doit durer au moins 1.8 secondes et respecter les limites de pixels du modèle et de la résolution sélectionnés. | VIDEO | Non | 1..3 emplacements (famille Seedance 2.0)<br>1..10 emplacements (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 emplacements (Seedance 2.5 Flash) |
| `reference_audios` | Emplacement extensible : connectez 1..N pistes audio de référence. La limite de nombre dépend du modèle (voir sections des modèles). Chaque audio doit durer au moins 1.8 secondes. | AUDIO | Non | 1..3 emplacements (famille Seedance 2.0)<br>1..10 emplacements (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 emplacements (Seedance 2.5 Flash) |
| `reference_assets` | Emplacement extensible : connectez 1..N chaînes d'ID d'asset pour des médias déjà téléversés dans la bibliothèque virtuelle Seedance. Chaque asset doit être Active. Vous pouvez faire référence à un asset dans le prompt avec des jetons tels que `asset1` ou `asset 1` ; le nœud les remplace par le libellé positionnel de l'asset (par exemple "Image 2" ou "Video 1"). | STRING | Non | 1..9 emplacements (famille Seedance 2.0)<br>1..30 emplacements (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 emplacements (Seedance 2.5 Flash) |
| `auto_downscale` | Réduit automatiquement l'échelle des vidéos de référence qui dépassent le budget de pixels du modèle pour la résolution sélectionnée. Le rapport d'aspect est préservé ; les vidéos déjà dans les limites ne sont pas modifiées. Par défaut : True. | BOOLEAN | Non | true<br>false |
| `auto_upscale` | Augmente automatiquement l'échelle des vidéos de référence dont le nombre de pixels est inférieur au minimum du modèle pour la résolution sélectionnée. Le rapport d'aspect est préservé ; les vidéos respectant déjà le minimum ne sont pas modifiées. Remarque : l'augmentation d'échelle d'une source à basse résolution n'ajoute pas de détail réel et peut produire des générations de qualité inférieure. Par défaut : False. Paramètre avancé. | BOOLEAN | Non | true<br>false |

**Remarque :** Au moins une image, une vidéo ou un asset de référence est requis pour exécuter le nœud (Seedance 2.6, Seedance 2.5 et Seedance 2.5 Flash acceptent également les références uniquement audio). Les vidéos et audios de référence doivent chacun durer au moins 1.8 secondes, et la durée combinée de toutes les vidéos de référence (et, séparément, de tous les audios de référence) ne doit pas dépasser le nombre total maximal de secondes du modèle sélectionné. Les images de référence doivent avoir un rapport d'aspect compris approximativement entre 2:5 et 5:2 (0.4 à 2.5), mesurer au moins 300x300 pixels et sont automatiquement réduites à une taille maximale de 6000 pixels sur le plus grand côté. Les options `task_type` "edit" et "extend" ne sont disponibles qu'avec Seedance 2.6, Seedance 2.5 et Seedance 2.5 Flash et nécessitent toutes deux au moins une vidéo de référence ; lorsque "edit" est utilisé, la sortie conserve la durée et le rapport d'aspect de la séquence source et les widgets `duration` et `ratio` sont ignorés ; lorsque "extend" est utilisé, la sortie ne contient que le segment nouvellement généré à la durée que vous avez définie. Les assets référencés doivent être au statut Active, sinon la tâche échoue. Chaque exécution renvoie son ID de tâche en tant que `draft_task_id`, mais seul l'ID d'une exécution `Seedance 2.5 Draft` peut être rendu par le nœud ByteDance Seedance 2.5 Draft to Final Video ; avec tout autre modèle, la sortie doit donc rester non connectée, sinon l'exécution échoue.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo générée, téléchargée depuis le fournisseur une fois la tâche de génération terminée. Contient de l'audio lorsque la génération audio est activée. | VIDEO |
| `draft_task_id` | ID de tâche renvoyé par l'exécution. Seule une exécution `Seedance 2.5 Draft` produit un draft que le nœud ByteDance Seedance 2.5 Draft to Final Video peut rendre ; avec tout autre modèle, la sortie doit rester non connectée, sinon l'exécution échoue. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2ReferenceNodeV2/fr.md)

---
**Source fingerprint (SHA-256):** `0812d9bb723c984c3f81b2717023f94b7f8a9b79cf0ae5380903e4b3467416f4`
