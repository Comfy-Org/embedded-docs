# PixVerse V7 Image to Video

Anime une image en vidéo jusqu'à 60 secondes avec PixVerse V7, avec éventuellement un audio natif. La sortie conserve le rapport d'aspect de l'image d'entrée. Choisissez la qualité, la durée et les paramètres audio ; le nœud attend que PixVerse termine et renvoie la vidéo finale.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | Image à animer. Son rapport d'aspect est conservé dans la sortie. | IMAGE | Oui | - |
| `model` | Modèle et paramètres de génération. | DYNAMIC_COMBO | Oui | `"PixVerse V7"` |

### Entrées PixVerse V7

Ces entrées apparaissent lorsque `model` est défini sur `"PixVerse V7"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt facultatif décrivant le mouvement à ajouter à l'image. Par défaut : chaîne vide. | STRING | Oui | 0 à 20000 caractères |
| `quality` | Résolution de sortie. La taille exacte des images dépend du rapport d'aspect, p. ex. 480p correspond à 854x480 en 16:9 et à 640x640 en 1:1. Par défaut : `"720p"`. | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Durée de la vidéo générée en secondes. Par défaut : 5. | INT | Oui | 3 à 60 |
| `generate_audio` | Générer une piste audio native en même temps que la vidéo. Par défaut : True. | BOOLEAN | Oui | True<br>False |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* L'image d'entrée doit avoir un rapport d'aspect compris entre 1:4 et 4:1.
* Le `prompt` est limité à 20000 caractères et peut être laissé vide.
* Le nœud attend que PixVerse termine la génération de la vidéo, puis la télécharge. La requête échoue avec une erreur lorsque PixVerse a déjà atteint son nombre maximal de générations simultanées, que le compte du fournisseur est à court de crédits, ou que la modération de contenu rejette la requête.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo générée. Inclut une piste audio native lorsque `generate_audio` est activé. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ImageToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `52ee7152bf644af717a892a6264740ec4737b8ae06f31b8832b6f63cdb1a166f`
