# Hy3D 3.6: Text to Model

Générez un modèle 3D texturé à partir d’un prompt texte avec Hunyuan3D 3.6 (Hy3D 3.6). Choisissez un style et un budget de faces, et renvoyez éventuellement un maillage non texturé composé uniquement de la géométrie.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Description textuelle du modèle à générer. Jusqu’à 1024 caractères. | STRING | Oui | 1 à 1024 caractères |
| `style` | Style du modèle généré. `qinghuaci` correspond à la porcelaine bleue et blanche. (par défaut : `"none"`) | COMBO | Oui | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | Nombre de faces cible approximatif ; le résultat peut différer. (par défaut : 500000) | INT | Oui | 1000 à 2000000 |
| `generate_type` | Ce que le nœud génère. `"Geometry"` renvoie un maillage non texturé uniquement au format GLB. | DYNAMIC_COMBO | Oui | `"Normal"`<br>`"Geometry"` |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées « Normal »

Ces entrées apparaissent lorsque `generate_type` est défini sur `"Normal"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture_resolution` | Résolution des textures générées. (par défaut : `"4k"`) | COMBO | Oui | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Générer des cartes de matériaux basées sur le rendu physique. (par défaut : False) | BOOLEAN | Oui | True<br>False |
| `bake_lighting` | Précalculer l’éclairage et les ombres dans la texture. Désactivé, conserve des couleurs de base plates qui se rééclairent correctement dans les applications 3D. (par défaut : False) | BOOLEAN | Oui | True<br>False |

**Contraintes :**

* Le prompt doit contenir au moins 1 caractère et au plus 1024 caractères.
* `face_count` n’est qu’une cible approximative ; le maillage renvoyé peut avoir un nombre de faces différent.
* Lorsque `generate_type` est défini sur `"Geometry"`, seule la sortie GLB est remplie ; les sorties OBJ et de texture restent vides.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `GLB` | Le modèle généré au format GLB. | FILE3DGLB |
| `OBJ` | Le modèle généré au format OBJ. Les textures sont fournies via les sorties de texture séparées, et la sortie est vide pour les exécutions en mode géométrie seule. | FILE3DOBJ |
| `texture_image` | La texture de couleur de base. | IMAGE |
| `metallic` | La carte de métallicité. Une image noire de 1x1 lorsque le résultat n’en contient aucune. | IMAGE |
| `normal` | La carte de normales. Une image noire de 1x1 lorsque le résultat n’en contient aucune. | IMAGE |
| `roughness` | La carte de rugosité. Une image noire de 1x1 lorsque le résultat n’en contient aucune. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
