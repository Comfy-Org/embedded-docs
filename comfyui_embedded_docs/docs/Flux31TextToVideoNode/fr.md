# Flux 3.1 Text to Video

Le nœud Flux 3.1 Text to Video génère une vidéo avec une piste audio synchronisée à partir d’un prompt textuel avec FLUX 3.1. Le prompt est interprété et développé par le service avant la génération, et le nœud renvoie le clip terminé dès qu’il est prêt.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Ce que vous souhaitez, en langage naturel ; le prompt est interprété et développé avant la génération. Décrivez séparément les sons ambiants, la musique et la parole pour un audio en couches. (par défaut : "") | STRING | Oui | Jusqu’à 32 768 caractères |
| `mode` | "quality" donne le meilleur résultat, surtout avec des références ; "fast" renvoie plus rapidement et coûte moins par seconde. (par défaut : "quality") | COMBO | Oui | "fast"<br>"quality" |
| `aspect_ratio` | Ratio d’aspect de sortie. "auto" est choisi à partir du prompt et des éventuelles entrées. (par défaut : "auto") | COMBO | Oui | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Durée du clip en secondes. (par défaut : "5") | COMBO | Oui | "5" à "20" (secondes entières) |
| `resolution` | Résolution de sortie. Les tailles sont des multiples de 32 ; ainsi, la 720p en 16:9 correspond à 1280x704. (par défaut : "720p") | COMBO | Oui | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolérance de modération ; 0 est la plus stricte. (paramètre avancé, par défaut : 4) | INT | Oui | 0 à 4 |
| `seed` | Graine servant à déterminer si le nœud doit être réexécuté ; FLUX choisit sa propre graine, donc les résultats réels sont non déterministes quelle que soit cette valeur. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

**Remarque :** Le prompt doit contenir au moins un caractère. Par rapport aux nœuds vidéo FLUX 3, le modèle 3.1 ajoute le ratio d’aspect vertical "9:21". Le prix affiché est basé sur `mode`, `resolution` et `duration`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le clip vidéo généré avec une piste audio synchronisée. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31TextToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `d6295fe89deeb5a309edb22833099e10471e874ff7973d5ca0d7aed942186035`
