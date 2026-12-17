# Hi3D : Diviser le modèle

Découpez un modèle en pièces imprimables avec Hi3D. Chaque pièce est renvoyée sous forme de maillage distinct dans un seul fichier GLB, ce qui permet de l'ouvrir comme un kit dans une visionneuse 3D ou un slicer.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model_3d` | Modèle à découper. GLB, STL ou OBJ, jusqu’à 200 Mo. | FILE3D | Oui | GLB<br>STL<br>OBJ |
| `mode` | `"character"` découpe une figurine selon une disposition de pièces, `"general"` découpe n'importe quel modèle en pièces selon la forme. La sélection d'un mode révèle ses propres entrées. | DYNAMIC_COMBO | Oui | `"character"`<br>`"general"` |
| `graine` | Graine qui contrôle si le nœud est réexécuté ; les résultats sont non déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées Character

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `template` | Disposition des pièces selon laquelle découper la figurine (par défaut : `"6 parts: head, torso, 2 arms, 2 legs"`). | COMBO | Oui | `"2 parts: head, body"`<br>`"3 parts: head, torso with arms, legs"`<br>`"4 parts: head, torso with arms, 2 legs"`<br>`"4 parts: head with torso, 2 arms, legs"`<br>`"5 parts: head with torso, 2 arms, 2 legs"`<br>`"6 parts: head, torso, 2 arms, 2 legs"` |
| `joint` | Style de liaison entre les pièces (par défaut : `"ball"`). | COMBO | Oui | `"none"`<br>`"ball"`<br>`"dovetail"`<br>`"pin"` |
| `merge_joints` | Fixer les joints aux pièces au lieu d'en faire des pièces séparées (par défaut : True). Ignoré lorsque `joint` vaut `"none"`. | BOOLEAN | Oui | True / False |

### Entrées General

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `detail` | Niveau de finesse du découpage du modèle (par défaut : `"medium"`). | COMBO | Oui | `"low"`<br>`"medium"`<br>`"high"` |

**Remarque :** L'entrée doit être au format GLB, STL ou OBJ. Le nœud vérifie le format avant le téléversement et rejette les autres formats.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `GLB` | Un fichier GLB avec chaque pièce sous forme de maillage distinct. | FILE3DGLB |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DSplitModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `d1f50abfffe008c836d4d58146494d8cdd42ba89c130f51b62305032b6851e20`
