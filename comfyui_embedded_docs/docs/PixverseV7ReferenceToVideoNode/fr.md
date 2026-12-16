# PixVerse V7 Reference to Video

Génère une vidéo de jusqu’à 60 secondes à partir d’images, de vidéos et d’audio de référence avec PixVerse V7. Nommez les références dans le prompt, par exemple '@Image1 danse comme @Video1 sur le rythme de @Audio1'. Connectez au moins une référence ; le nœud attend que PixVerse ait terminé et renvoie la vidéo finale.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model` | Modèle et paramètres de génération. | DYNAMIC_COMBO | Oui | `"PixVerse V7"` |

### Entrées PixVerse V7

Ces entrées apparaissent lorsque `model` est défini sur `"PixVerse V7"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `images` | Images de référence pour des personnages, des produits, des scènes ou un style, nommées @Image1, @Image2, ... dans le prompt. | AUTOGROW | Non | 0 à 30 images |
| `videos` | Vidéos de référence pour le mouvement, le mouvement de caméra ou le contenu à modifier, nommées @Video1, @Video2, ... dans le prompt. Au moins 3 secondes chacune et au plus 30 secondes au total. Leur durée est facturée en plus de la sortie. | AUTOGROW | Non | 0 à 5 vidéos |
| `audios` | Audio de référence pour les voix, la musique ou le rythme, nommé @Audio1, @Audio2, ... dans le prompt. Au moins 3 secondes chacun et au plus 30 secondes au total. | AUTOGROW | Non | 0 à 5 fichiers audio |
| `prompt` | Prompt décrivant comment utiliser les références, qui sont nommées @Image1, @Video1, @Audio1. Facultatif lorsque seul l’audio est connecté. Par défaut : chaîne vide. | STRING | Oui | 0 à 20000 caractères |
| `aspect_ratio` | Rapport d’aspect de sortie. `auto` nécessite une image ou une vidéo de référence. | COMBO | Oui | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"`<br>`"auto"` |
| `quality` | Résolution de sortie. La taille exacte de l’image dépend du rapport d’aspect ; par exemple, 480p correspond à 854x480 en 16:9 et à 640x640 en 1:1. Par défaut : `"720p"`. | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Durée de la vidéo générée, en secondes. Par défaut : 5. | INT | Oui | 3 à 60 |
| `generate_audio` | Générer une piste audio native en même temps que la vidéo. Par défaut : True. | BOOLEAN | Oui | True<br>False |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes, quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* Connectez au moins une image, une vidéo ou un audio de référence.
* `aspect_ratio` `"auto"` nécessite qu’une image ou une vidéo de référence soit connectée ; avec uniquement de l’audio, choisissez un rapport d’aspect fixe.
* Le prompt est obligatoire, sauf si seul l’audio est connecté, et il est limité à 20000 caractères.
* Chaque vidéo de référence et chaque clip audio de référence doit durer au moins 3 secondes ; les vidéos connectées peuvent totaliser au plus 30 secondes (la même limite s’applique aux clips audio).
* Les vidéos de référence sont converties au format MP4 (H.264) ; une vidéo dépassant 50 Mo déclenche une erreur, et les vidéos dont le côté long dépasse 3836 pixels sont réduites.
* Les références sont désignées par @Image1, @Video1, @Audio1, etc. ; nommer une référence non connectée déclenche une erreur.
* Le nœud attend que PixVerse ait terminé de générer la vidéo, puis la télécharge. La requête échoue avec une erreur lorsque PixVerse a déjà atteint son nombre maximal de générations simultanées, que le compte du fournisseur est à court de crédits ou que la modération de contenu rejette le prompt.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo générée. Inclut une piste audio native lorsque `generate_audio` est activé. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ReferenceToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `a8475c8824059703f8abb4d1b957118b3d4464ced47f74f72254a8cc601e1f25`
