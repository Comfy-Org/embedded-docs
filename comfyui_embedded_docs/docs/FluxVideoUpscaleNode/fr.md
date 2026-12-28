# Flux — mise à l’échelle vidéo (ancien)

Flux Video Upscale met à l'échelle un clip vidéo de 1,5 à 3 fois à l'aide de la super-résolution FLUX. En mode creative, il restaure et invente les détails fins ; en mode precise, il accentue la netteté de la source sans la modifier.

**Remarque :** Ce nœud est marqué comme obsolète dans le code source.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `video` | Clip source d'une durée maximale de 60 secondes avec un rapport d'aspect compris entre 1:4 et 4:1 ; les clips de 61 secondes maximum sont ramenés à 60 secondes. La sortie conserve la fréquence d'images de la source jusqu'à 30 fps (60 fps devient 30 fps) et est plafonnée à environ 14,4 mégapixels par image. | VIDEO | Oui | Jusqu'à 60 secondes de durée ; rapport d'aspect entre 1:4 et 4:1 |
| `upscale_factor` | Taille de sortie par rapport à la source. Les sources très volumineuses sont mises à l'échelle par un facteur inférieur à celui demandé en raison du plafond par image. (par défaut : 2.0) | FLOAT | Oui | 1.5 à 3.0 (pas : 0.1) |
| `mode` | 'creative' restaure et invente les détails fins, idéal pour les séquences générées, les textures et les paysages. 'precise' accentue la netteté de la source sans la modifier, pour les visages, les produits et les séquences réelles. (par défaut : "creative") | COMBO | Oui | "creative"<br>"precise" |
| `prompt` | Description facultative du clip en phrases complètes qui oriente les détails améliorés ; le mode creative ignore les phrases de trois mots ou moins. Laisser vide pour une mise à l'échelle neutre. (par défaut : vide) | STRING | Oui | Texte multiligne |
| `auto_downscale` | Réduit automatiquement l'échelle des sources dont la surface dépasse 2560x1440 pixels afin de respecter la limite d'entrée. Le rapport d'aspect est préservé ; les vidéos plus petites ne sont pas modifiées. (par défaut : true) | BOOLEAN | Oui | true<br>false |
| `safety_tolerance` | Tolérance de modération, 0 est la plus stricte. (par défaut : 2, paramètre avancé) | INT | Oui | 0 à 4 |
| `seed` | Graine permettant de déterminer si le nœud doit être réexécuté ; FLUX choisit sa propre graine, les résultats réels sont donc non déterministes quelle que soit cette valeur. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

Remarque : la vidéo source doit durer jusqu'à 60 secondes avec un rapport d'aspect compris entre 1:4 et 4:1. Si `auto_downscale` est désactivé et que la surface de la vidéo dépasse 2560x1440 pixels, le nœud génère une erreur. La sortie conserve la fréquence d'images de la source jusqu'à 30 fps (60 fps devient 30 fps) et est plafonnée à environ 14,4 mégapixels par image, de sorte que les sources très volumineuses peuvent être mises à l'échelle par un facteur inférieur à celui demandé. Chaque côté de la sortie doit mesurer au moins 130 pixels de long.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le clip vidéo mis à l'échelle. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNode/fr.md)

---
**Source fingerprint (SHA-256):** `55e3e816b3524cfebe21eca86c13de94af5a2f0566fd2b0369cb65351e1cf426`
