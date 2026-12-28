# Meshy : Modifier le modèle

Le nœud Meshy: Edit Model remodèle un modèle Meshy non texturé à partir d'une invite d'une phrase, en utilisant l'API Meshy. Le résultat est un nouveau GLB haute définition non texturé que le nœud Texture Model peut texturer tel quel.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `meshy_task_id` | ID de tâche d'un modèle Meshy non texturé : Text to Model, Image ou Multi-Image to Model avec la texture désactivée, ou une modification antérieure. Les modèles texturés, Smart Topology et basse définition sont refusés. Liez soit ce paramètre, soit `model_3d`. | MESHY_TASK_ID, STRING | Non | N/A |
| `model_3d` | Un fichier GLB non texturé et étanche à modifier au lieu d'un ID de tâche ; Meshy refuse les fichiers texturés et les fichiers présentant des trous. Liez soit ce paramètre, soit `meshy_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Non | N/A |
| `reference_images` | Jusqu'à 5 images montrant à quoi la modification doit ressembler. Emplacement extensible : connectez les images à `image_1` jusqu'à `image_5`. | AUTOGROW | Non | Jusqu'à 5 images |
| `invite` | Une phrase décrivant une modification de forme : ajouter, supprimer, agrandir ou remodeler une partie. Le modèle entier peut changer. Pour la couleur ou le matériau, utilisez Texture Model. | STRING | Oui | 1 à 600 caractères |
| `graine` | Non envoyé à Meshy. Modifiez-le pour relancer la modification avec les mêmes entrées (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** Liez exactement l'un de `meshy_task_id` et `model_3d`. `model_3d` n'accepte que les fichiers GLB. Les images de référence peuvent être traitées par lots ; le nombre total d'images compte dans la limite de 5.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `meshy_task_id` | ID de tâche du modèle modifié, pour les nœuds Meshy ultérieurs. | MESHY_TASK_ID, STRING |
| `GLB` | GLB haute définition non texturé. Texture Model l'accepte tel quel ; il dépasse la limite de rigging, donc Rig Model le refuse. | FILE3DGLB |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyEditModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `abcdf95c0dfbfed13bad5b789db900b01efe46cbc0118b25ce3e09179f3c8abf`
