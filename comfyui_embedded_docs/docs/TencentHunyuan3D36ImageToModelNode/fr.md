# Hy3D 3.6: Image(s) to Model

Générez un modèle 3D texturé à partir d'une ou plusieurs images avec Hunyuan3D 3.6 (Hy3D 3.6). Une vue de face est requise et jusqu'à trois vues supplémentaires peuvent être connectées pour améliorer le résultat.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | Vue de face du sujet. | IMAGE | Oui | - |
| `image_left` | Vue de gauche du sujet. Facultatif. | IMAGE | Non | - |
| `image_right` | Vue de droite du sujet. Facultatif. | IMAGE | Non | - |
| `image_back` | Vue arrière du sujet. Facultatif. | IMAGE | Non | - |
| `face_count` | Nombre de faces cible approximatif ; le résultat peut différer. (par défaut : 500000) | INT | Oui | 1000 à 2000000 |
| `generate_type` | Ce que le nœud génère. `"Geometry"` renvoie uniquement un maillage non texturé au format GLB. | DYNAMIC_COMBO | Oui | `"Normal"`<br>`"Geometry"` |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées `"Normal"`

Ces entrées apparaissent lorsque `generate_type` est défini sur `"Normal"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture_resolution` | Résolution des textures générées. (par défaut : `"4k"`) | COMBO | Oui | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Génère des cartes de matériaux en rendu physiquement réaliste. (par défaut : False) | BOOLEAN | Oui | True<br>False |
| `bake_lighting` | Bake l'éclairage et les ombres dans la texture. Désactivé, conserve les couleurs de base à plat qui se rééclairent correctement dans les applications 3D. (par défaut : False) | BOOLEAN | Oui | True<br>False |

**Contraintes :**

* Chaque image est réduite à au plus 4900 pixels sur le côté le plus long avant l'envoi, et doit toujours mesurer au moins 128 pixels sur chaque côté après cette réduction.
* Connecter l'une des entrées `image_left`, `image_right` ou `image_back` bascule la requête en mode multi-vues.
* `face_count` n'est qu'une cible approximative ; le maillage renvoyé peut avoir un nombre de faces différent.
* Lorsque `generate_type` est défini sur `"Geometry"`, seule la sortie GLB est remplie ; les sorties OBJ et textures restent vides.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `GLB` | Le modèle généré au format GLB. | FILE3DGLB |
| `OBJ` | Le modèle généré au format OBJ, avec ses textures. Vide pour les exécutions en mode géométrie seule. | FILE3DOBJ |
| `texture_image` | La texture de couleur de base. | IMAGE |
| `metallic` | La carte métallique. Une image noire de 1x1 lorsqu'il n'y en a pas dans le résultat. | IMAGE |
| `normal` | La carte normale. Une image noire de 1x1 lorsqu'il n'y en a pas dans le résultat. | IMAGE |
| `roughness` | La carte de rugosité. Une image noire de 1x1 lorsqu'il n'y en a pas dans le résultat. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
