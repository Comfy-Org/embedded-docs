# MAGI-2 Référence vers vidéo

Génère une vidéo à partir d'un prompt textuel et d'images, de vidéos ou d'audio de référence avec le modèle MAGI-2. Les médias de référence permettent de maintenir la cohérence des personnages, des lieux, des mouvements de caméra ou des voix, et sont référencés dans le prompt sous la forme @Image1, @Video1 et @Audio1. Le nœud téléverse les références, soumet la requête à l'API MAGI et renvoie une vidéo 1080p de 4 à 30 secondes avec audio natif lorsque `generate_audio` est activé. Au moins une entrée de référence est requise.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `prompt` | Description textuelle de la vidéo. Référencez les entrées connectées sous la forme @Image1, @Video1 et @Audio1, numérotées par type dans l'ordre d'entrée ; chaque image d'un lot compte. Doit contenir au moins un caractère non blanc. Par défaut : vide. | STRING | Oui | Texte multiligne, jusqu'à 15 000 caractères |
| `reference_images` | Emplacement extensible : connectez jusqu'à 10 images de référence. Chaque emplacement contient une image, et chaque image d'un lot compte dans la limite. | IMAGE | Non | 0 à 10 images |
| `reference_videos` | Emplacement extensible : connectez jusqu'à 5 vidéos de référence. Les clips de plus de 30 s sont coupés à leurs 30 premières secondes, et chaque type est limité à 30 s au total ; chaque vidéo doit durer au moins 2 s. | VIDEO | Non | 0 à 5 vidéos |
| `reference_audios` | Emplacement extensible : connectez jusqu'à 5 extraits audio de référence. Les extraits de plus de 30 s sont coupés à leurs 30 premières secondes, et chaque type est limité à 30 s au total ; l'audio de moins de 2 s est complété par du silence. | AUDIO | Non | 0 à 5 extraits audio |
| `duration` | Durée de la vidéo de sortie en secondes. Par défaut : 5. | INT | Oui | 4 à 30 secondes (pas : 1) |
| `aspect_ratio` | Format d'image de la vidéo de sortie. Par défaut : 16:9. | COMBO | Oui | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | "1080p" |
| `generate_audio` | Indique si la vidéo de sortie contient une piste audio native. Par défaut : true. | BOOLEAN | Oui | true<br>false |
| `seed` | Graine utilisée pour la génération. La modification de la graine réexécute le nœud ; les résultats de MAGI-2 varient même avec la même graine. Par défaut : 42. | INT | Oui | 0 à 4294967295 |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le fichier vidéo généré. Inclut une piste audio lorsque `generate_audio` est activé. | VIDEO |

**Contraintes :**

- Connectez au moins une entrée de référence image, vidéo ou audio ; le nœud échoue lorsque les trois emplacements de référence sont vides.
- Le prompt est obligatoire ; un prompt vide ou ne contenant que des espaces est rejeté.
- Au maximum 10 images de référence au total, en comptant chaque image de chaque lot.
- Chaque vidéo de référence doit durer au moins 2 s. Les clips de plus de 30 s sont coupés à leurs 30 premières secondes, et la durée totale de chaque type de référence est plafonnée à 30 s. Lorsque des références sont coupées, elles sont extraites depuis le début du clip.
- L'audio de référence de moins de 2 s est complété par du silence. Les vidéos de référence de plus de 200 Mo sont réduites avant le téléversement à un budget de 1920×1080 pixels (2 073 600 pixels) en conservant le rapport d’aspect.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ReferenceToVideoApi/fr.md)

---
**Source fingerprint (SHA-256):** `b9bb733691c459cca647b8ffdbe089481a2be5f4ff33610ad4327f61fea98d7f`
