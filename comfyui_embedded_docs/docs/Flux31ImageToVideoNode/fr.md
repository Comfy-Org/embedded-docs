# Flux 3.1 Image to Video

Le nœud Flux 3.1 Image to Video anime une image avec FLUX 3.1 : l’image devient l’image d’ouverture d’un clip qui contient également un audio synchronisé. Le prompt décrit comment la scène doit se déplacer et sonoriser, et le nœud renvoie le clip final une fois qu’il est prêt.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `start_frame` | L’image d’ouverture du clip. | IMAGE | Oui | N/A |
| `prompt` | Comment la scène doit se déplacer et sonoriser ; le prompt est interprété et développé avant la génération. (par défaut : "") | STRING | Oui | Jusqu’à 32 768 caractères |
| `mode` | "quality" donne le meilleur résultat, en particulier avec des références ; "fast" renvoie le résultat plus tôt et coûte moins cher par seconde. (par défaut : "quality") | COMBO | Oui | "fast"<br>"quality" |
| `aspect_ratio` | Format d’image de sortie. "auto" est choisi à partir du prompt et des éventuelles entrées. (par défaut : "auto") | COMBO | Oui | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Durée du clip en secondes. (par défaut : "5") | COMBO | Oui | "5" à "20" (secondes entières) |
| `resolution` | Résolution de sortie. Les tailles sont des multiples de 32, donc la 720p en 16:9 correspond à 1280x704. (par défaut : "720p") | COMBO | Oui | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolérance de modération ; 0 est la plus stricte. (paramètre avancé, par défaut : 4) | INT | Oui | 0 à 4 |
| `seed` | Graine pour déterminer si le nœud doit être réexécuté ; FLUX choisit sa propre graine, donc les résultats réels sont non déterministes quelle que soit cette valeur. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

**Note :** Le prompt doit contenir au moins un caractère. L’image `start_frame` est téléversée vers le service avant le début de la génération. Le prix affiché dépend de `mode`, `resolution` et `duration`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le clip vidéo généré avec un audio synchronisé. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `11de63f397eaa6b02e6a4afe443ccb04b29463be1c5bd33180ae6f54019573ab`
