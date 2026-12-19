# Hi3D : Modèle multicolore

Réduisez un modèle texturé à quelques couleurs unies pour l'impression 3D multi-matériaux avec Hi3D. Chaque région de couleur est renvoyée sous forme de maillage distinct, ce qui permet à un trancheur de lui assigner un filament.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model_3d` | Un modèle GLB texturé. | FILE3D | Oui | GLB |
| `couleurs` | Nombre de couleurs unies à conserver ; 0 utilise autant de couleurs que nécessaire au modèle (par défaut : 4). | INT | Oui | 0 à 8 |
| `format` | Format du fichier de sortie. Le 3MF s'ouvre dans les trancheurs ; il n'a pas d'aperçu (par défaut : `"GLB"`). | COMBO | Oui | `"GLB"`<br>`"3MF"` |
| `graine` | Graine qui contrôle si le nœud est réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_3d` | Le modèle recoloré dans le format sélectionné. | FILE3D |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMulticolorModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `6726661a97b5b66d0c8323c0977fb8ca69fc1493e6ea0cfd6405f5c673099988`
