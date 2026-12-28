# Rodin 3D low-poly intelligent

Le nœud Rodin 3D Smart Low-Poly crée un modèle low-poly propre à partir d'images, d'une invite textuelle, d'une tâche Rodin ou d'un modèle 3D existant, en utilisant l'API Rodin. Vous choisissez le nombre de faces et le mode de maillage, et le résultat peut être texturé dans le même appel.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `source` | À partir de quoi construire le modèle low-poly. | DYNAMIC_COMBO | Oui | `"images"`<br>`"text"`<br>`"Rodin task"`<br>`"3D model"` |
| `graine` | Non envoyé à Rodin. Modifiez-le pour relancer avec les mêmes entrées (par défaut : 42). | INT | Oui | 0 à 2147483647 |

Chaque option de source affiche ses propres entrées source ainsi que les paramètres low-poly pour cette source, listés ci-dessous.

### Entrées images

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `images` | 1 à 5 vues du même objet. Emplacement extensible : connectez des images à `image_1` jusqu'à `image_5`. | AUTOGROW | Oui | 1 à 5 images |
| `face_count` | Nombre approximatif de triangles ; un quad compte pour deux. NGon en renvoie généralement moins (par défaut : 4000). | INT | Oui | 200 à 10000 |
| `mesh_mode` | Les fichiers glb et stl stockent toujours des triangles ; utilisez fbx ou obj pour conserver les quads et les n-gones (par défaut : `"Quad"`). | COMBO | Oui | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj et stl sont fournis sans textures (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None renvoie uniquement la géométrie et ignore les paramètres de texture (par défaut : `"PBR"`). | COMBO | Oui | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Niveau de détail de la texture (par défaut : `"medium"`). | COMBO | Oui | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Taille de la texture : 2K pour Basic et 4K pour High, ou 6K et 12K avec texture_mode extreme-high (par défaut : `"Basic"`). | COMBO | Oui | `"Basic"`<br>`"High"` |
| `uhd_texture` | Renforce les détails fins de la texture et double la taille de la texture de couleur de base, sauf avec texture_mode extreme-high. Laissez-la désactivée si le résultat présente des artefacts (par défaut : False). | BOOLEAN | Oui | False<br>True |

### Entrées text

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Description textuelle du modèle (par défaut : vide). | STRING | Oui | 1 à 1024 caractères |
| `face_count` | Nombre approximatif de triangles ; un quad compte pour deux. NGon en renvoie généralement moins (par défaut : 4000). | INT | Oui | 200 à 10000 |
| `mesh_mode` | Les fichiers glb et stl stockent toujours des triangles ; utilisez fbx ou obj pour conserver les quads et les n-gones (par défaut : `"Quad"`). | COMBO | Oui | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj et stl sont fournis sans textures (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None renvoie uniquement la géométrie et ignore les paramètres de texture (par défaut : `"PBR"`). | COMBO | Oui | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Niveau de détail de la texture (par défaut : `"medium"`). | COMBO | Oui | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Taille de la texture : 2K pour Basic et 4K pour High, ou 6K et 12K avec texture_mode extreme-high (par défaut : `"Basic"`). | COMBO | Oui | `"Basic"`<br>`"High"` |
| `uhd_texture` | Renforce les détails fins de la texture et double la taille de la texture de couleur de base, sauf avec texture_mode extreme-high. Laissez-la désactivée si le résultat présente des artefacts (par défaut : False). | BOOLEAN | Oui | False<br>True |

### Entrées tâche Rodin

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `rodin_task_id` | ID de tâche d'un nœud Rodin Gen-2.5. Les textures sont refaites à partir des images ou de l'invite de cette tâche. | RODIN_TASK_ID, STRING | Oui | N/A |
| `face_count` | Nombre approximatif de triangles ; un quad compte pour deux. NGon en renvoie généralement moins (par défaut : 4000). | INT | Oui | 200 à 10000 |
| `mesh_mode` | Les fichiers glb et stl stockent toujours des triangles ; utilisez fbx ou obj pour conserver les quads et les n-gones (par défaut : `"Quad"`). | COMBO | Oui | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj et stl sont fournis sans textures (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None renvoie uniquement la géométrie et ignore les paramètres de texture (par défaut : `"PBR"`). | COMBO | Oui | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Niveau de détail de la texture (par défaut : `"medium"`). | COMBO | Oui | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Taille de la texture : 2K pour Basic et 4K pour High, ou 6K et 12K avec texture_mode extreme-high (par défaut : `"Basic"`). | COMBO | Oui | `"Basic"`<br>`"High"` |
| `uhd_texture` | Renforce les détails fins de la texture et double la taille de la texture de couleur de base, sauf avec texture_mode extreme-high. Laissez-la désactivée si le résultat présente des artefacts (par défaut : False). | BOOLEAN | Oui | False<br>True |

### Entrées modèle 3D

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model_3d` | Un fichier GLB, FBX, OBJ, STL ou USDZ, +Y vers le haut, ou +Z vers le haut pour STL. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Oui | N/A |
| `face_count` | Nombre approximatif de triangles ; un quad compte pour deux. NGon en renvoie généralement moins (par défaut : 4000). | INT | Oui | 200 à 10000 |
| `mesh_mode` | Les fichiers glb et stl stockent toujours des triangles ; utilisez fbx ou obj pour conserver les quads et les n-gones (par défaut : `"Quad"`). | COMBO | Oui | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj et stl sont fournis sans textures (par défaut : `"glb"`). | COMBO | Oui | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `transfer_texture` | Transfère les textures propres du modèle vers le maillage low-poly. Un modèle créé avec le matériau Shaded ressort noir ; utilisez la source tâche Rodin pour celui-ci (par défaut : True). | BOOLEAN | Oui | False<br>True |
| `resolution` | Taille de la texture : 2K pour Basic, 4K pour High (par défaut : `"Basic"`). | COMBO | Oui | `"Basic"`<br>`"High"` |

**Remarque :** L'option images accepte au maximum 5 images ; une image en lot compte une fois par trame. L'invite textuelle doit comporter de 1 à 1024 caractères. `uhd_texture` est une entrée avancée.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_file` | Le modèle 3D low-poly généré dans le format de fichier sélectionné. | FILE3DANY |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_PolyGen/fr.md)

---
**Source fingerprint (SHA-256):** `0b1e11a35fc2ba7cb390d9280c362ad54b2761ae4e51cab782544e76a7c1e9f0`
