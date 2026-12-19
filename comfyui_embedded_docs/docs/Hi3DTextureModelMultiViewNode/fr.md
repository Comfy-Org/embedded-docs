# Hi3D : Texture du modèle (vues multiples)

Peindre un modèle GLB existant à partir d'une vue de face et, en option, de vues arrière, gauche et droite avec Hi3D. La géométrie est conservée ; les vues guident uniquement la texture.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model_3d` | Tout modèle GLB, texturé ou non. La géométrie est conservée. | FILE3D | Oui | GLB |
| `Avant` | Vue de face du modèle qui fournit les nouvelles couleurs. Obligatoire. | IMAGE | Oui | Image unique |
| `Arrière` | Vue arrière facultative du modèle. | IMAGE | Non | Image unique |
| `Gauche` | Vue facultative du côté gauche du modèle. | IMAGE | Non | Image unique |
| `Droite` | Vue facultative du côté droit du modèle. | IMAGE | Non | Image unique |
| `pbr` | Ajouter une carte métallic-roughness (par défaut : True). | BOOLEAN | Oui | True ou False |
| `Graine` | Graine qui contrôle si le nœud se réexécute ; les résultats sont non déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** L'entrée doit être un fichier GLB. Le nœud vérifie le format avant le téléversement et rejette tout autre format. Seule `front` est requise ; connectez n'importe quelle combinaison de `back`, `left` et `right`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `GLB` | Le modèle repeint au format GLB. | FILE3DGLB |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelMultiViewNode/fr.md)

---
**Source fingerprint (SHA-256):** `6de4c671c100724b5c7a46483f559133adef1543045c37bff7d83f607ad8fb47`
