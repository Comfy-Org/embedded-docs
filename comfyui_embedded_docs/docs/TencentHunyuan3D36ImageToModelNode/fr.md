# Hy3D 3.6: Image(s) to Model

Générez un modèle 3D texturé à partir d’une ou plusieurs images avec Hunyuan3D 3.6 (Hy3D 3.6). Une vue de face est requise et jusqu’à trois vues supplémentaires peuvent être connectées pour améliorer le résultat.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `image` | Vue de face du sujet. | IMAGE | Oui | - |
| `image gauche` | Vue de gauche du sujet. Facultative. | IMAGE | Non | - |
| `image droite` | Vue de droite du sujet. Facultative. | IMAGE | Non | - |
| `image arrière` | Vue arrière du sujet. Facultative. | IMAGE | Non | - |
| `nombre de faces` | Nombre de faces cible approximatif ; le résultat peut différer. (par défaut : 500000) | INT | Oui | 1000 à 2000000 |
| `type de génération` | Ce que le nœud génère. `"Geometry"` renvoie uniquement un maillage non texturé au format GLB, que la sortie OBJ contient également. | DYNAMIC_COMBO | Oui | `"Normal"`<br>`"Geometry"` |
| `graine` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées "Normal"

Ces entrées apparaissent lorsque `type de génération` est défini sur `"Normal"`.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `texture_resolution` | Résolution des textures générées. (par défaut : `"4k"`) | COMBO | Oui | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Générer des cartes de matériaux à rendu physiquement réaliste. (par défaut : False) | BOOLEAN | Oui | True<br>False |
| `bake_lighting` | Cuire l’éclairage et les ombres dans la texture. Désactivé conserve des couleurs de base plates qui s’éclairent correctement dans les applications 3D. (par défaut : False) | BOOLEAN | Oui | True<br>False |

**Contraintes :**

* Chaque image est réduite à au plus 4900 pixels sur le côté long avant le téléversement, et doit encore mesurer au moins 128 pixels de chaque côté après cette réduction.
* Connecter l’une quelconque des entrées `image gauche`, `image droite` ou `image arrière` fait basculer la requête en mode multi-vues.
* `nombre de faces` n’est qu’une cible approximative ; le maillage renvoyé peut avoir un nombre de faces différent.
* La sortie OBJ porte le même fichier GLB dès que la réponse de l'API ne contient aucun fichier OBJ ; les exécutions `"Geometry"` n'en renvoient jamais, c'est pourquoi la sortie GLB contient le maillage et les sorties de texture restent vides.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `GLB` | Le modèle généré au format GLB. | FILE3DGLB |
| `OBJ` | Le modèle généré au format OBJ, avec ses textures. Lorsque la réponse ne contient aucun fichier OBJ, cette sortie porte le même fichier GLB que la sortie GLB. | FILE3DOBJ |
| `image de texture` | La texture de couleur de base. | IMAGE |
| `métallique` | La carte de métallicité. Vide pour les exécutions en mode géométrie uniquement ; une image noire de 1x1 lorsqu’un résultat OBJ n’a pas de carte de métallicité. | IMAGE |
| `normale` | La carte de normales. Vide pour les exécutions en mode géométrie uniquement ; une image noire de 1x1 lorsqu’un résultat OBJ n’a pas de carte de normales. | IMAGE |
| `rugosité` | La carte de rugosité. Vide pour les exécutions en mode géométrie uniquement ; une image noire de 1x1 lorsqu’un résultat OBJ n’a pas de carte de rugosité. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `de674017776b7371d1cef882a787c361a7a71cd1d2b0592388c163738afa4710`
