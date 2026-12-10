# Flux 3.1 Reference to Video

Le nœud Flux 3.1 Reference to Video génère une vidéo avec audio synchronisé à partir de 1 à 8 références avec FLUX 3.1. Les images portent les sujets et les réglages, un clip prête son mouvement ou est modifié sur place, et l’audio devient la musique ou la voix. Les références sont désignées dans le prompt par `@Image1`, `@Video1` et `@Audio1`, numérotées par type dans l’ordre de connexion.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `images` | Images de référence, désignées dans le prompt par `@Image1`, `@Image2`, etc. Une entrée groupée compte une fois par image. | IMAGE | Non | 0 à 8 images |
| `videos` | Clips de référence, désignés par `@Video1`, `@Video2`, etc. Seules les 20 premières secondes de chaque clip sont utilisées. | VIDEO | Non | 0 à 8 clips |
| `audios` | Audio de référence, désigné par `@Audio1`, `@Audio2`, etc. Chaque clip peut durer jusqu’à 60 secondes. | AUDIO | Non | 0 à 8 clips |
| `prompt` | Ce que le clip doit montrer et donner à entendre, et à quoi sert chaque référence ; désignez-les par `@Image1`, `@Video1` et `@Audio1`. Pour modifier un clip, connectez-le comme vidéo et indiquez ce qui change et ce qui reste. (par défaut : "") | STRING | Oui | Jusqu’à 32 768 caractères |
| `mode` | "quality" donne le meilleur résultat, en particulier avec des références ; "fast" revient plus tôt et coûte moins cher par seconde. (par défaut : "quality") | COMBO | Oui | "fast"<br>"quality" |
| `aspect_ratio` | Format d’image de sortie. "auto" est choisi à partir du prompt et des éventuelles entrées. (par défaut : "auto") | COMBO | Oui | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Durée du clip en secondes. (par défaut : "5") | COMBO | Oui | "5" à "20" (secondes entières) |
| `resolution` | Résolution de sortie. Les tailles sont des multiples de 32, ainsi le 720p en 16:9 correspond à 1280x704. (par défaut : "720p") | COMBO | Oui | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Tolérance de modération, 0 étant le plus strict. (paramètre avancé, par défaut : 4) | INT | Oui | 0 à 4 |
| `seed` | Graine pour déterminer si le nœud doit être réexécuté ; FLUX choisit sa propre graine, donc les résultats réels sont non déterministes quelle que soit cette valeur. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

**Contraintes :**

- Connectez 1 à 8 références au total parmi `images`, `videos` et `audios`. Le nœud compte séparément chaque image d’un lot.
- Une balise de référence dans le prompt doit correspondre à une entrée connectée. Par exemple, `@Image2` échoue lorsqu’une seule image est connectée, et `@Audio1` échoue lorsqu’aucun audio n’est connecté.
- Le prompt doit contenir au moins un caractère.
- Le prix affiché est basé sur `mode`, `resolution` et `duration`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le clip vidéo généré avec audio synchronisé. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ReferenceToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `721c927a89515b9796d7660f0036376e969daa72cec91941574378014bac0440`
