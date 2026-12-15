# Hy3D 3.6: Image(s) to Model

Générez un modèle 3D texturé à partir d’une ou plusieurs images avec Hunyuan3D 3.6 (Hy3D 3.6). Une vue de face est requise et jusqu’à trois vues supplémentaires peuvent être connectées pour améliorer le résultat.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `image` | Vue de face du sujet. | IMAGE | Oui | - |
| `image_left` | Vue de gauche du sujet. Facultative. | IMAGE | Non | - |
| `image_right` | Vue de droite du sujet. Facultative. | IMAGE | Non | - |
| `image_back` | Vue arrière du sujet. Facultative. | IMAGE | Non | - |
| `face_count` | Nombre de faces cible approximatif ; le résultat peut différer. (par défaut : 500000) | INT | Oui | 1000 à 2000000 |
| `generate_type` | Ce que le nœud génère. `"Geometry"` renvoie uniquement un maillage non texturé au format GLB. | DYNAMIC_COMBO | Oui | `"Normal"`<br>`"Geometry"` |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées "Normal"

Ces entrées apparaissent lorsque `generate_type` est défini sur `"Normal"`.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `texture_resolution` | Résolution des textures générées. (par défaut : `"4k"`) | COMBO | Oui | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Générer des cartes de matériaux à rendu physiquement réaliste. (par défaut : False) | BOOLEAN | Oui | True<br>False |
| `bake_lighting` | Cuire l’éclairage et les ombres dans la texture. Désactivé conserve des couleurs de base plates qui s’éclairent correctement dans les applications 3D. (par défaut : False) | BOOLEAN | Oui | True<br>False |

**Contraintes :**

* Chaque image est réduite à au plus 4900 pixels sur le côté long avant le téléversement, et doit encore mesurer au moins 128 pixels de chaque côté après cette réduction.
* Connecter l’une quelconque des entrées `image_left`, `image_right` ou `image_back` fait basculer la requête en mode multi-vues.
* `face_count` n’est qu’une cible approximative ; le maillage renvoyé peut avoir un nombre de faces différent.
* Lorsque `generate_type` est défini sur `"Geometry"`, seule la sortie GLB est remplie ; les sorties OBJ et texture restent vides.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `GLB` | Le modèle généré au format GLB. | FILE3DGLB |
| `OBJ` | Le modèle généré au format OBJ, avec ses textures. Vide pour les exécutions en mode géométrie uniquement. | FILE3DOBJ |
| `texture_image` | La texture de couleur de base. | IMAGE |
| `metallic` | La carte de métallicité. Vide pour les exécutions en mode géométrie uniquement ; une image noire de 1x1 lorsqu’un résultat OBJ n’a pas de carte de métallicité. | IMAGE |
| `normal` | La carte de normales. Vide pour les exécutions en mode géométrie uniquement ; une image noire de 1x1 lorsqu’un résultat OBJ n’a pas de carte de normales. | IMAGE |
| `roughness` | La carte de rugosité. Vide pour les exécutions en mode géométrie uniquement ; une image noire de 1x1 lorsqu’un résultat OBJ n’a pas de carte de rugosité. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
