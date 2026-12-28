# Pruna P-Video-2 Pro Lipsync

Synchronisez les lèvres d'une personne dans une vidéo avec une nouvelle parole à l'aide de Pruna P-Video-2 Pro Lipsync. La parole devient la bande-son et la sortie est rendue à 24 i/s.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `video` | Vidéo avec un visage visible, d'au moins 1 seconde et jusqu'à 200 Mo en H.264 MP4. En présence de plusieurs visages, un seul est synchronisé. La sortie est au maximum en 1080p. | VIDEO | Oui | Au moins 1 seconde ; jusqu'à 200 Mo en H.264 MP4 |
| `audio` | Nouvelle parole, d'au moins 1 seconde. La sortie a la durée du plus court entre la vidéo et l'audio ; au moins l'un des deux doit faire 60 secondes ou moins. | AUDIO | Oui | Au moins 1 seconde |
| `seed` | Graine pour la génération (par défaut : 42). La même graine reproduit le résultat. | INT | Oui | 0 à 2147483647<br>Pas : 1 |

**Remarques :**

- La vidéo doit contenir un visage visible et durer au moins 1 seconde ; l'audio doit durer au moins 1 seconde.
- La sortie a la durée du plus court entre la vidéo et l'audio ; au moins l'un des deux doit donc faire 60 secondes ou moins, sinon le nœud génère une erreur.
- La vidéo peut faire au maximum 200 Mo en H.264 MP4 et la sortie est au maximum en 1080p.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `video` | La vidéo avec la nouvelle parole synchronisée sur les lèvres. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaLipsyncNode/fr.md)

---
**Source fingerprint (SHA-256):** `1869a471b1e7bff76e47850f73831b6e14c1f08c4ddcac5665d834d381040734`
