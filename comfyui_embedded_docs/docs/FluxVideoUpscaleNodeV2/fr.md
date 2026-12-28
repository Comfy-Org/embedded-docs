# Flux — mise à l’échelle vidéo V2

Flux Video Upscale V2 agrandit une vidéo avec FLUX Video Upscaler V2, soit vers une taille d'image fixe 1080p, 2K ou 4K, soit par un facteur de 1 à 5. Le mode créatif restaure et invente des détails fins, ce qui convient aux séquences générées ; le mode précis accentue la source sans la modifier, ce qui convient aux visages, aux produits et aux séquences réelles. Le clip est téléversé, la tâche BFL est interrogée régulièrement, et la vidéo finale est renvoyée à la fréquence d'images source jusqu'à 30 i/s (60 i/s devient 30 i/s).

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `vidéo` | Clip source d'une durée maximale de 60 secondes, avec un rapport d'aspect compris entre 1:4 et 4:1 ; les clips d'une durée maximale de 61 secondes sont coupés à 60. La sortie conserve la fréquence d'images source jusqu'à 30 i/s (60 i/s devient 30 i/s) et est limitée à environ 14,4 mégapixels par image. | VIDEO | Oui | Jusqu'à 60 secondes de durée ; rapport d'aspect compris entre 1:4 et 4:1 |
| `target_resolution` | Taille de sortie. `"1080p"`, `"2K"` et `"4K"` ajustent le résultat pour qu'il tienne dans 1920x1080, 2560x1440 ou 3840x2160 pixels, avec rotation pour les clips en portrait ; `"by factor"` utilise `upscale_factor` à la place. Une source trop petite pour remplir la cible au facteur maximal (5x en mode créatif, 3x en mode précis) produit une sortie plus petite. | DYNAMIC_COMBO | Oui | `"2K"`<br>`"4K"`<br>`"1080p"`<br>`"by factor"` |
| `mode` | `"creative"` restaure et invente des détails fins, idéal pour les séquences générées, les textures et les paysages. `"precise"` accentue la source sans la modifier, pour les visages, les produits et les séquences réelles. (par défaut : `"creative"`) | COMBO | Oui | `"creative"`<br>`"precise"` |
| `prompt` | Description facultative du clip en phrases complètes qui oriente les détails améliorés ; le mode créatif ignore les phrases de trois mots ou moins. Laisser vide pour un agrandissement neutre. (par défaut : vide) | STRING | Oui | Texte multiligne |
| `auto_downscale` | Réduit les sources trop grandes au lieu de les rejeter : au-dessus de 2560x1440 pixels en surface, ou au-dessus de la résolution cible. Le rapport d'aspect est préservé. (par défaut : true) | BOOLEAN | Oui | true<br>false |
| `safety_tolerance` | Tolérance de modération, 0 étant la plus stricte. (par défaut : 2, paramètre avancé) | INT | Oui | 0 à 4 |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; FLUX choisit sa propre graine, les résultats réels sont donc non déterministes quelle que soit cette valeur. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

### Entrées « by factor »

Ces entrées apparaissent lorsque `target_resolution` est défini sur `"by factor"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `upscale_factor` | Taille de sortie par rapport à la source : jusqu'à 5x en mode créatif et 3x en mode précis ; 1x affine le clip sans l'agrandir. Le plafond d'environ 14,4 mégapixels par image limite le facteur : une source 720p atteint environ 3,9x. (par défaut : 2.0) | FLOAT | Oui | 1.0 à 5.0 (pas : 0.1) |

Une taille cible est appliquée sous forme de facteur d'agrandissement limité à la limite du mode (5x en mode créatif, 3x en mode précis), de sorte qu'une source trop petite pour remplir le cadre à ce facteur produit une sortie plus petite, et qu'une source plus grande que la cible est d'abord réduite. Lorsque `auto_downscale` est désactivé, le nœud s'arrête avec une erreur au lieu de réduire. La sortie conserve la fréquence d'images source jusqu'à 30 i/s (60 i/s devient 30 i/s) et est limitée à environ 14,4 mégapixels par image, de sorte que les sources très grandes peuvent être agrandies par un facteur inférieur à celui demandé. Chaque côté de la sortie doit mesurer au moins 130 pixels de long.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le clip vidéo agrandi. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNodeV2/fr.md)

---
**Source fingerprint (SHA-256):** `da388adcfa1bac33bde892d633b79bc920679c929f8ae8c4789d7241a9b34ab1`
