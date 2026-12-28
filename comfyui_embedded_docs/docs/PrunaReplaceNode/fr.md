# Pruna P-Video-2 Pro Replace

Remplacez une ou deux personnes dans une vidéo par les personnes de vos photos à l'aide de Pruna P-Video-2 Pro Replace. Le mouvement, la caméra et le son de la vidéo sont conservés, et le rendu est effectué à 24 i/s.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `video` | Vidéo source, d'une durée de 1 à 120 secondes, avec un rapport d'aspect de 1:4 à 4:1. | VIDEO | Oui | 1 à 120 secondes ; rapport d'aspect 1:4 à 4:1 |
| `images` | Une photo par nouvelle personne. Deux photos correspondent à deux personnes : sans prompt, elles remplacent les personnes de gauche à droite, et si la vidéo ne montre qu'une personne, une deuxième est ajoutée. | AUTOGROW | Oui | 1 à 2 images |
| `prompt` | Facultatif : qui devient qui. Si la vidéo comporte plusieurs personnes ou des coupes, indiquez qui remplacer dans chaque plan, par exemple « Dans chaque plan, remplacez uniquement la jeune femme par la femme de l'image 1. Gardez le vieil homme inchangé. » (par défaut : vide) Jusqu'à 5000 caractères. | STRING | Oui | Jusqu'à 5000 caractères |
| `resolution` | Résolution de sortie (par défaut : `"768p"`). | COMBO | Oui | `"480p"`<br>`"768p"`<br>`"1080p"`<br>`"2k"`<br>`"4k"` |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647<br>Pas : 1 |

**Notes :**

- Connectez au moins une photo de la nouvelle personne ; le nœud lève une erreur lorsqu'aucune photo n'est connectée.
- La vidéo source doit durer de 1 à 120 secondes avec un rapport d'aspect de 1:4 à 4:1. Le prompt accepte au maximum 5000 caractères.
- Lorsque la vidéo source possède une piste audio, celle-ci est conservée dans la sortie.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `video` | La vidéo avec les personnes remplacées. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaReplaceNode/fr.md)

---
**Source fingerprint (SHA-256):** `fdc507c234137b3894d21dc7eef80319604985011ad71d0f8abaddae513fab08`
