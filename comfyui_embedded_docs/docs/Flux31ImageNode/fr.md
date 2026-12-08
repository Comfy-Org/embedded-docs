# FLUX 3.1 Image

FLUX 3.1 Image génère une image à partir d’un prompt avec FLUX 3.1 de Black Forest Labs, ou modifie et combine jusqu’à 10 images de référence. Faites référence aux images de référence connectées comme image 1, image 2, etc., et aux boîtes du nœud Create Bounding Boxes comme `<box_1>`, `<box_2>`. L’entrée `mode` fait un compromis entre coût et qualité, et un masque facultatif limite une modification à une partie de l’image 1.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Ce qu’il faut générer, ou la modification à apporter. Faites référence aux images de référence connectées comme image 1, image 2, etc. (par défaut : "") | STRING | Oui | 1 à 32768 caractères |
| `images` | Emplacement extensible pour les images de référence ; connectez jusqu’à 10 images au total, ou 9 lorsqu’un masque est utilisé. Le masque et "match image 1" s’appliquent à l’image 1. | IMAGE | Non | 0 à 10 images |
| `mask` | Les zones blanches de l’image 1 peuvent changer, les zones noires restent telles quelles. Doit avoir le même rapport d’aspect que l’image 1. | MASK | Non | - |
| `bounding_boxes` | Boîtes facultatives issues du nœud Create Bounding Boxes qui placent des objets ou du texte. Les positions sont relatives au cadre de sortie, et un clic place un objet à cet endroit, sur environ 10 % du cadre. | ARRAY | Non | 0 à 32 boîtes |
| `mode` | `quality` est meilleur pour le texte, de nombreuses références et les détails fins ; `fast` coûte moins cher. (par défaut : "quality") | COMBO | Oui | `"fast"`<br>`"quality"` |
| `aspect_ratio` | `auto` choisit un ratio à partir du prompt ou suit une référence unique ; `match image 1` conserve le cadrage de l’image 1. (par défaut : "auto") | COMBO | Oui | `"auto"`<br>`"match image 1"`<br>`"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"7:5"`<br>`"4:3"`<br>`"5:4"`<br>`"1:1"`<br>`"4:5"`<br>`"3:4"`<br>`"5:7"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `resolution` | Taille de sortie : 1K correspond à 1 mégapixel, 1.5K à 2 MP, 2K à 4 MP, 2.5K à 8 MP, 3.5K à 12 MP et 4K à 16 MP. `match image 1` conserve la taille de l’image 1, jusqu’à 4K. (par défaut : "2K") | COMBO | Oui | `"1K"`<br>`"1.5K"`<br>`"2K"`<br>`"2.5K"`<br>`"3.5K"`<br>`"4K"`<br>`"match image 1"` |
| `grounding` | Laisse le modèle rechercher sur le Web des faits et des images de référence. `auto` effectue une recherche lorsque le prompt le nécessite, `force` le fait toujours et `off` ne le fait jamais. (par défaut : "auto") | COMBO | Oui | `"off"`<br>`"auto"`<br>`"force"` |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quel que soit la graine. (par défaut : 42) | INT | Oui | 0 à 4294967295 |
| `safety_tolerance` | Tolérance de modération, 0 est la plus stricte. (par défaut : 4) | INT | Oui | 0 à 4 |

`safety_tolerance` est une entrée avancée, et `seed` inclut les contrôles Control After Generate dans l’interface utilisateur.

Les images de référence sont téléversées avant l’envoi de la requête. Un même emplacement peut contenir un lot, et chaque image de chaque lot compte dans la limite de 10 images.

"match image 1" et le masque nécessitent une image 1 connectée. Avec "match image 1", le cadrage peut être au maximum de 8:1, et son utilisation pour `resolution` nécessite que l’image 1 fasse au moins 0,25 mégapixel.

Avec un masque connecté, connectez au plus 9 images, conservez `aspect_ratio` sur `auto` ou `match image 1`, donnez au masque le rapport d’aspect de l’image 1, et attendez-vous à un résultat ne dépassant pas trois fois la surface de l’image 1.

Le prix affiché dépend de `mode` et `resolution` : de 0,02145 $ pour `fast` en 1K à 0,1573 $ pour `fast` en 4K, et de 0,0429 $ pour `quality` en 1K à 0,4004 $ pour `quality` en 4K.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `IMAGE` | L’image générée, téléchargée depuis le résultat de FLUX 3.1. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageNode/fr.md)

---
**Source fingerprint (SHA-256):** `bea27cf5504ad071ca9607a92398e7c222541313736cbb33eaa57a3ddaea5553`
