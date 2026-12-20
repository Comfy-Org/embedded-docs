# Hy3D 3.6: Text to Model

Générez un modèle 3D texturé à partir d'une invite textuelle avec Hunyuan3D 3.6 (Hy3D 3.6). Choisissez un style et un budget de faces, et renvoyez éventuellement un maillage uniquement géométrique non texturé.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `invite` | Description textuelle du modèle à générer. Jusqu'à 1024 caractères. | STRING | Oui | 1 à 1024 caractères |
| `style` | Style du modèle généré. `qinghuaci` est la porcelaine bleue et blanche. (par défaut : `"none"`) | COMBO | Oui | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `nombre de faces` | Nombre de faces cible approximatif ; le résultat peut différer. (par défaut : 500000) | INT | Oui | 1000 à 2000000 |
| `generate_type` | Ce que le nœud génère. `"Geometry"` renvoie un maillage non texturé au format GLB uniquement, que la sortie OBJ porte également. | DYNAMIC_COMBO | Oui | `"Normal"`<br>`"Geometry"` |
| `graine` | La graine détermine si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées « Normal »

Ces entrées apparaissent lorsque `generate_type` est défini sur `"Normal"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture_resolution` | Résolution des textures générées. (par défaut : `"4k"`) | COMBO | Oui | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Générer des cartes de matériaux basées sur le rendu physiquement réaliste (PBR). (par défaut : False) | BOOLEAN | Oui | True<br>False |
| `bake_lighting` | Cuire l'éclairage et les ombres dans la texture. Désactivé, conserve des couleurs de base plates qui s'éclairent correctement dans les applications 3D. (par défaut : False) | BOOLEAN | Oui | True<br>False |

**Contraintes :**

* L'invite doit contenir au moins 1 caractère et au plus 1024 caractères.
* `nombre de faces` n'est qu'une cible approximative ; le maillage renvoyé peut avoir un nombre de faces différent.
* La sortie OBJ porte le même fichier GLB dès que la réponse de l'API ne contient aucun fichier OBJ ; les exécutions `"Geometry"` n'en renvoient jamais, c'est pourquoi la sortie GLB contient le maillage et les sorties de texture restent vides.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `GLB` | Le modèle généré au format GLB. | FILE3DGLB |
| `OBJ` | Le modèle généré au format OBJ. Les textures arrivent via les sorties de texture séparées. Lorsque la réponse ne contient aucun fichier OBJ, cette sortie porte le même fichier GLB que la sortie GLB. | FILE3DOBJ |
| `texture_image` | La texture de couleur de base. | IMAGE |
| `métallique` | La carte métallique. Vide pour les exécutions en mode géométrie seule ; une image noire 1x1 lorsqu'un résultat OBJ ne comporte pas de carte métallique. | IMAGE |
| `normale` | La carte de normales. Vide pour les exécutions en mode géométrie seule ; une image noire 1x1 lorsqu'un résultat OBJ ne comporte pas de carte de normales. | IMAGE |
| `rugosité` | La carte de rugosité. Vide pour les exécutions en mode géométrie seule ; une image noire 1x1 lorsqu'un résultat OBJ ne comporte pas de carte de rugosité. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `c178bffefd97ef71e3d1ee19179d4b6fce9fbcb6080c79ac07e96f33b832d2d4`
