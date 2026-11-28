# MAGI-2 Image vers vidéo

Anime une première image, ou effectue un mouvement d’une première image à une dernière image, avec le modèle MAGI-2. Le nœud téléverse les images, soumet le prompt et les paramètres à l’API MAGI, puis renvoie une vidéo 1080p de 4 à 30 secondes avec audio natif lorsque `generate_audio` est activé. Le résultat varie d’une exécution à l’autre même lorsque la graine est inchangée.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `first_frame` | Image utilisée comme première image de la vidéo. | IMAGE | Oui | - |
| `prompt` | Description textuelle du mouvement et du contenu de la vidéo. Doit contenir au moins un caractère non blanc. Par défaut : vide. | STRING | Oui | Texte multiligne, jusqu'à 15 000 caractères |
| `duration` | Durée de la vidéo de sortie en secondes. Par défaut : 5. | INT | Oui | 4 à 30 secondes (pas : 1) |
| `aspect_ratio` | Rapport d’aspect de la vidéo de sortie. Avec "auto", le ratio le plus proche de la première image est utilisé et MAGI-2 étire les images à ce ratio. Par défaut : auto. | COMBO | Oui | "auto"<br>"16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | "1080p" |
| `generate_audio` | Indique si la vidéo de sortie contient une piste audio native. Par défaut : true. | BOOLEAN | Oui | true<br>false |
| `seed` | Graine utilisée pour la génération. Modifier la graine relance le nœud ; les résultats de MAGI-2 varient même avec la même graine. Par défaut : 42. | INT | Oui | 0 à 4294967295 |
| `last_frame` | Image utilisée comme dernière image de la vidéo. Laissez-la non connectée pour générer uniquement à partir de la première image. | IMAGE | Non | - |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le fichier vidéo généré. Inclut une piste audio lorsque `generate_audio` est activé. | VIDEO |

**Contraintes :**

- Le prompt est requis ; un prompt vide ou composé uniquement d’espaces est rejeté.
- `duration` accepte uniquement des secondes entières, de 4 à 30.
- Avec `aspect_ratio` défini sur "auto", les images sont étirées selon le ratio le plus proche de la première image.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ImageToVideoApi/fr.md)

---
**Source fingerprint (SHA-256):** `249b7ddca0219f1ecb2fcab23d54926b0c2ba1b1e6b315b2c3043b3de8d23da6`
