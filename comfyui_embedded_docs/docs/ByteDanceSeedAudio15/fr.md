# ByteDance Seed Audio 1.5

Générez de la parole, des dialogues multi-locuteurs et des chansons avec paroles avec ByteDance Seed Audio 1.5, ainsi que l'ambiance, les effets sonores et la musique qui les entourent, à partir d'une seule invite. Clonez jusqu'à 6 voix à partir de clips, utilisez une voix prédéfinie ou laissez une image de personnage choisir la voix. Jusqu'à 6 minutes d'audio par exécution.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `prompt` | Écrivez entre guillemets les mots exacts à prononcer ou à chanter ; le modèle refuse les invites sans paroles prononcées, donc les invites contenant uniquement des effets sonores ou de la musique échouent. Décrivez les voix, l'émotion et les sons en dehors des guillemets, et faites référence aux clips vocaux sous la forme `@Audio1`, `@Audio2`, ... dans l'ordre des sockets. Pour une durée fixe, utilisez des horodatages comme `[0.0s:5.0s]` ou indiquez ce qui remplit le reste, sinon le modèle risque de babiller. Jusqu'à 6 minutes. | STRING | Oui | Jusqu'à 6 minutes d'audio |
| `reference_mode` | Mode de conditionnement de la voix : `"text only"` décrit tout dans l'invite, `"voice clips"` clone jusqu'à 6 clips, `"preset voice"` utilise une voix intégrée, et `"character image"` permet au modèle de choisir une voix adaptée à une image. | DYNAMIC_COMBO | Oui | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Accélère (valeur positive) ou ralentit (valeur négative) la parole finale. (par défaut : 0) | INT | Oui | -50 à 100 |
| `pitch_rate` | Décalage de hauteur en demi-tons. (par défaut : 0) | INT | Oui | -12 à 12 |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées "voice clips"

Ces entrées apparaissent lorsque `reference_mode` est défini sur `"voice clips"`.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `voices` | Voix à cloner, référencées sous la forme `@Audio1`, `@Audio2`, ... dans l'invite, dans l'ordre des sockets. Les 30 premières secondes de chaque clip sont utilisées. | AUTOGROW | Oui | 1 à 6 clips |

### Entrées "preset voice"

Ces entrées apparaissent lorsque `reference_mode` est défini sur `"preset voice"`.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `preset_voice` | Voix intégrée qui lit les lignes entre guillemets dans l'invite. Les balises `@AudioN` ne sont pas utilisées comme références dans ce mode. | COMBO | Oui | Voix prédéfinies intégrées (première option sélectionnée par défaut) |

### Entrées "character image"

Ces entrées apparaissent lorsque `reference_mode` est défini sur `"character image"`.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `image` | Une image de personnage ; le modèle choisit une voix qui lui correspond. | IMAGE | Oui | - |

**Contraintes :**

* L'invite doit contenir les mots à prononcer. Une invite contenant uniquement des effets sonores ou de la musique est rejetée par le modèle.
* En mode `"voice clips"`, les clips sont attribués dans l'ordre des sockets et référencés sous la forme `@Audio1`, `@Audio2`, ... dans l'invite. Seules les 30 premières secondes de chaque clip sont utilisées, et jusqu'à 6 clips peuvent être connectés.
* En mode `"character image"`, connectez exactement une image ; elle remplace les clips vocaux et les voix prédéfinies.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `AUDIO` | L'audio généré : parole, dialogue ou chanson avec son ambiance, ses effets et sa musique. | AUDIO |
| `subtitles` | Sous-titres pour le contenu parlé, au format SRT. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/fr.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
