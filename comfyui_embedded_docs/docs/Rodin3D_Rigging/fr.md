# Rigging Rodin 3D

Le nœud Rodin 3D Rigging ajoute un squelette et des poids de skinning à un personnage ou une créature 3D, avec une animation prédéfinie optionnelle, via l'API Rodin. Il prend un id de tâche Rodin ou un fichier de modèle 3D et renvoie le modèle riggé.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `rodin_task_id` | ID de tâche d'un nœud Rodin Gen-2.5. Liez soit ceci, soit `model_3d`. | RODIN_TASK_ID, STRING | Non | N/A |
| `model_3d` | Un fichier GLB, FBX, OBJ, STL ou USDZ d'un personnage, debout et orienté vers l'avant : +Y vers le haut et +Z vers l'avant, ou +Z vers le haut et -Y vers l'avant pour STL. Liez soit ceci, soit `rodin_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Non | N/A |
| `squelette` | auto choisit le squelette le plus proche. Choisissez-en un vous-même pour ajouter une animation. | DYNAMIC_COMBO | Oui | `"auto"`<br>`"human"`<br>`"quadruped"`<br>`"bird"`<br>`"dragon"`<br>`"kaiju"` |
| `skinning_method` | Comment la surface suit les os. Essayez l'autre si des parties s'étirent ou se déchirent. Entrée avancée (par défaut : `"core"`). | COMBO | Oui | `"shell"`<br>`"core"` |
| `graine` | Non envoyé à Rodin. Modifiez-le pour relancer avec les mêmes entrées (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées auto

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `export_format` | Avec model_3d, fbx casse les textures des modèles qui ont des cartes normal, metallic ou roughness ; utilisez glb, ou rodin_task_id au lieu de model_3d (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"` |

### Entrées human

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `animation` | Clip d'animation prédéfinie à jouer sur le rig. `none` n'ajoute aucune animation (par défaut : `"none"`). | COMBO | Oui | `"none"`<br>Plusieurs options disponibles (220 animations humaines) |
| `in_place` | Conserver une animation en boucle, comme une marche sur place, au lieu d'avancer (par défaut : False). | BOOLEAN | Oui | False<br>True |
| `export_format` | Avec model_3d, fbx casse les textures des modèles qui ont des cartes normal, metallic ou roughness ; utilisez glb, ou rodin_task_id au lieu de model_3d. Les squelettes Unreal Engine 5, Unity et ActorCore nécessitent rodin_task_id d'un modèle Gen-2.5 ; les modèles créés en mode Fast ou avec polygon_count 2K-Triangle ou 20K-Triangle ne sont pas pris en charge (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"`<br>`"fbx (Unreal Engine 5)"`<br>`"fbx (Unity)"`<br>`"fbx (ActorCore)"` |

### Entrées quadruped

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `animation` | Clip d'animation prédéfinie à jouer sur le rig. `none` n'ajoute aucune animation (par défaut : `"none"`). | COMBO | Oui | `"none"`<br>Plusieurs options disponibles (187 animations quadrupèdes) |
| `in_place` | Conserver une animation en boucle, comme une marche sur place, au lieu d'avancer (par défaut : False). | BOOLEAN | Oui | False<br>True |
| `export_format` | Avec model_3d, fbx casse les textures des modèles qui ont des cartes normal, metallic ou roughness ; utilisez glb, ou rodin_task_id au lieu de model_3d (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"` |

### Entrées bird

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `animation` | Clip d'animation prédéfinie à jouer sur le rig. `none` n'ajoute aucune animation (par défaut : `"none"`). | COMBO | Oui | `"none"`<br>`"fly (bird_000001)"`<br>`"fly start (bird_000000)"`<br>`"glide (bird_000002)"`<br>`"hovering (bird_000003)"`<br>`"idle standing (bird_000004)"`<br>`"run (bird_000005)"`<br>`"walk (bird_000006)"` |
| `in_place` | Conserver une animation en boucle, comme une marche sur place, au lieu d'avancer (par défaut : False). | BOOLEAN | Oui | False<br>True |
| `export_format` | Avec model_3d, fbx casse les textures des modèles qui ont des cartes normal, metallic ou roughness ; utilisez glb, ou rodin_task_id au lieu de model_3d (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"` |

### Entrées dragon

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `animation` | Clip d'animation prédéfinie à jouer sur le rig. `none` n'ajoute aucune animation (par défaut : `"none"`). | COMBO | Oui | `"none"`<br>Plusieurs options disponibles (187 animations quadrupèdes) |
| `in_place` | Conserver une animation en boucle, comme une marche sur place, au lieu d'avancer (par défaut : False). | BOOLEAN | Oui | False<br>True |
| `export_format` | Avec model_3d, fbx casse les textures des modèles qui ont des cartes normal, metallic ou roughness ; utilisez glb, ou rodin_task_id au lieu de model_3d (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"` |

### Entrées kaiju

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `animation` | Clip d'animation prédéfinie à jouer sur le rig. `none` n'ajoute aucune animation (par défaut : `"none"`). | COMBO | Oui | `"none"`<br>Plusieurs options disponibles (220 animations humaines) |
| `in_place` | Conserver une animation en boucle, comme une marche sur place, au lieu d'avancer (par défaut : False). | BOOLEAN | Oui | False<br>True |
| `export_format` | Avec model_3d, fbx casse les textures des modèles qui ont des cartes normal, metallic ou roughness ; utilisez glb, ou rodin_task_id au lieu de model_3d (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"` |

**Remarque :** Liez exactement un des deux : `rodin_task_id` ou `model_3d` ; un chargeur sans fichier compte comme vide. Les formats d'export Unreal Engine 5, Unity et ActorCore nécessitent `rodin_task_id` d'un nœud Rodin Gen-2.5 au lieu de `model_3d`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_file` | Le modèle 3D riggé dans le format d'export sélectionné, avec l'animation choisie lorsqu'elle est définie. | FILE3DANY |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Rigging/fr.md)

---
**Source fingerprint (SHA-256):** `374ba1bce958123db385fa85848efe709eed674314b7d458a20415bbc8c5fe14`
