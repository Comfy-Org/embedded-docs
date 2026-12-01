# ByteDance Seed Audio 1.5 Video to Audio

Doublez une vidéo avec ByteDance Seed Audio 1.5 : parole synchronisée à l’image, avec ambiance, effets sonores et musique assortis. Clonez jusqu’à 6 voix à partir de clips ou utilisez une voix prédéfinie. Le nœud renvoie la vidéo avec sa nouvelle bande-son, la bande-son seule et les sous-titres.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `video` | Vidéo à doubler, de 4 secondes à 6 minutes. Les vidéos supérieures à 1920x1080 sont redimensionnées à la baisse, et la vidéo de sortie conserve cette taille. | VIDEO | Oui | 4 secondes à 6 minutes |
| `prompt` | Écrivez les mots exacts à prononcer entre guillemets ; le modèle refuse les prompts sans mots à prononcer. Décrivez les voix, l’émotion et les sons en dehors des guillemets, et référencez les clips vocaux comme `@Audio1`, `@Audio2`, ... dans l’ordre des sockets. Sur une vidéo où quelqu’un parle, écrivez ce que cette personne dit ; cette personne conserve sa propre voix. L’audio a la même durée que la vidéo. | STRING | Oui | 1 à 6 minutes |
| `reference_mode` | Mode de conditionnement de la voix : `"text only"` décrit tout dans le prompt, `"voice clips"` clone jusqu’à 6 clips, et `"preset voice"` utilise une voix intégrée. | DYNAMIC_COMBO | Oui | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Décalage de hauteur en demi-tons. (par défaut : 0) | INT | Oui | -12 à 12 |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées "voice clips"

Ces entrées apparaissent lorsque `reference_mode` est défini sur `"voice clips"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `voices` | Voix à cloner, référencées comme `@Audio1`, `@Audio2`, ... dans le prompt, dans l’ordre des sockets. Les 30 premières secondes de chaque clip sont utilisées. | AUTOGROW | Oui | 1 à 6 clips |

### Entrées "preset voice"

Ces entrées apparaissent lorsque `reference_mode` est défini sur `"preset voice"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `preset_voice` | Voix intégrée qui lit le prompt. Les balises `@AudioN` ne sont pas utilisées comme références dans ce mode. | COMBO | Oui | Voix prédéfinies intégrées (première option sélectionnée par défaut) |

**Contraintes :**

* La vidéo doit durer entre 4 secondes et 6 minutes. Les vidéos supérieures à 1920x1080 sont redimensionnées avant le téléversement, et la vidéo renvoyée conserve cette taille plus petite.
* Le prompt doit contenir les mots à prononcer, sinon le modèle signale qu’aucune parole n’a été trouvée.
* En mode `"voice clips"`, jusqu’à 6 clips peuvent être connectés et seules les 30 premières secondes de chaque clip sont utilisées.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo d’entrée avec la bande-son générée. | VIDEO |
| `AUDIO` | La bande-son générée seule : parole, ambiance, effets et musique. | AUDIO |
| `subtitles` | Sous-titres de la parole générée, au format SRT. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/fr.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
