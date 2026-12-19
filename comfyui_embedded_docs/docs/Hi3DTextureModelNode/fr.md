# Hi3D : Modèle de texture

Peignez un modèle GLB existant à partir d'une image de référence avec Hi3D. La géométrie est conservée, seule la surface change : le nœud réhabille ainsi un scan ou un modèle en argile sans remaillage.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `model_3d` | Tout modèle GLB, texturé ou non. La géométrie est conservée. | FILE3D | Oui | GLB |
| `Image` | Image de référence qui fournit les nouvelles couleurs. | IMAGE | Oui | Image unique |
| `Modèle` | Niveau de texture. `"Flash"` produit une texture de 4096 px, `"Quality"` une texture de 8192 px (par défaut : `"Quality"`). | COMBO | Oui | `"Flash"`<br>`"Quality"` |
| `pbr` | Ajouter une carte métallic-roughness (par défaut : True). | BOOLEAN | Oui | True / False |
| `Graine` | Graine qui contrôle si le nœud est réexécuté ; les résultats sont non déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** L'entrée doit être un fichier GLB. Le nœud vérifie le format avant l'envoi et rejette tout autre format.

## Sorties

| Nom de la sortie | Description | Type de données |
|------------------|-------------|-----------------|
| `GLB` | Le modèle repeint au format GLB. | FILE3DGLB |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `50dad7242d6389d6dc99b4fbbb1ec3d750efb3d6d71a279ebe3ea9f7e3fa0cc3`
