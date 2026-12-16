# PixVerse V7 Text to Video

Génère une vidéo d'une durée maximale de 60 secondes à partir d'un prompt textuel avec PixVerse V7, avec éventuellement un audio natif. Envoyez le prompt ainsi que le rapport d'aspect, la qualité, la durée et les paramètres audio choisis ; le nœud attend que PixVerse termine la génération, puis renvoie la vidéo finale.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model` | Modèle et paramètres de génération. | DYNAMIC_COMBO | Oui | `"PixVerse V7"` |

### Entrées PixVerse V7

Ces entrées apparaissent lorsque `model` est défini sur `"PixVerse V7"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt pour la génération de la vidéo. Les horodatages tels que [0s-3s] placent les actions et les coupes sur la chronologie. Par défaut : chaîne vide. | STRING | Oui | 1 à 20000 caractères |
| `aspect_ratio` | Rapport d'aspect de sortie. | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"` |
| `quality` | Résolution de sortie. La taille exacte de l'image dépend du rapport d'aspect, p. ex. 480p correspond à 854x480 en 16:9 et à 640x640 en 1:1. Par défaut : `"720p"`. | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Durée de la vidéo générée en secondes. Par défaut : 5. | INT | Oui | 3 à 60 |
| `generate_audio` | Générer une piste audio native avec la vidéo. Par défaut : True. | BOOLEAN | Oui | True<br>False |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* Le `prompt` ne doit pas être vide après suppression des espaces environnants et est limité à 20000 caractères.
* Le nœud attend que PixVerse termine la génération de la vidéo, puis la télécharge. La requête échoue avec une erreur lorsque PixVerse exécute déjà son nombre maximal de générations simultanées, que le compte du fournisseur est à court de crédits ou que la modération de contenu rejette le prompt.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo générée. Inclut une piste audio native lorsque `generate_audio` est activé. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7TextToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `a2296cae9911ac83f454e91bd3f157e13ea7dc605cf247b4ea8cf26242af2e88`
