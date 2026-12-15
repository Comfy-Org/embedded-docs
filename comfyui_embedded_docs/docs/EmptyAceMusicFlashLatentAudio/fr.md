# Empty ACE Music Flash Latent Audio

Crée un latent audio vide pour le modèle ACE Music v1 Flash, dimensionné pour le nombre de secondes demandé. Connectez le latent là où un latent est attendu, et connectez la sortie `seconds` de ACE Music Flash Generate Music à l'entrée `seconds` de ce nœud afin que le latent corresponde toujours à la chanson lorsqu'elle se termine avant la durée maximale.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `seconds` | Longueur du latent audio en secondes (par défaut : 30). | FLOAT | Oui | 0.04 à 600 (pas : 0.04) |
| `batch_size` | Nombre d'échantillons latents dans le lot (par défaut : 1). | INT | Oui | 1 à 4096 |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `LATENT` | Le latent audio vide, avec 128 canaux et une trame par 1/25 de seconde d'audio. | LATENT |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/fr.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
