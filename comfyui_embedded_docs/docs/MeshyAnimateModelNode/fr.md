# Meshy : Animer le modèle

Ce nœud applique une action d'animation de la bibliothèque ou un clip Video to Motion à un personnage 3D précédemment riggé à l'aide du service Meshy. Il prend un ID de tâche issu d'une opération de rigging antérieure et, soit un ID d'action qui sélectionne une animation de la bibliothèque, soit un ID de tâche de mouvement du nœud Meshy : Video to Motion, puis renvoie le modèle animé aux formats GLB et FBX.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `rig_task_id` | L'ID de tâche unique provenant d'une opération de rigging de personnage Meshy précédemment terminée. | MESHY_RIGGED_TASK_ID, STRING | Oui | N/A |
| `action_id` | Le numéro d'ID de l'action d'animation à appliquer. Consultez https://docs.meshy.ai/en/api/animation-library pour obtenir la liste des valeurs disponibles. Utilisé uniquement lorsque `motion_task_id` est vide. (par défaut : 0) | INT | Non | 0 à 1264 |
| `motion_task_id` | L'ID de tâche d'un clip Video to Motion à lire au lieu de `action_id`. Le rig doit être bipède. | MESHY_MOTION_TASK_ID, STRING | Non | - |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_file` | Un identifiant de chaîne pour le modèle animé. Cette sortie est fournie uniquement à des fins de compatibilité ascendante. | STRING |
| `GLB` | Le fichier de modèle 3D animé au format GLB. | FILE3DGLB |
| `FBX` | Le fichier de modèle 3D animé au format FBX. | FILE3DFBX |

**Remarque :** Un clip sélectionné avec `motion_task_id` peut revenir sans fichier FBX ; dans ce cas la sortie `FBX` est vide et seul le GLB est renvoyé.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyAnimateModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `7eca28b2c6b8aed95f7aeacdd73abc2c880599d5986eb5a73dbd4bca5fea5682`
