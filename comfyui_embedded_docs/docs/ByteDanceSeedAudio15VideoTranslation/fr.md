# ByteDance Seed Audio 1.5 Video Translation

Traduisez la parole d'une vidéo vers une autre langue avec ByteDance Seed Audio 1.5, en conservant les voix des locuteurs, la musique de fond et les effets sonores. Le nœud renvoie la vidéo doublée, sa nouvelle bande-son et des sous-titres dans la langue cible et dans la langue d'origine.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `video` | Vidéo à doubler, de 4 secondes à 6 minutes, avec parole audible. Les vidéos supérieures à 1920x1080 sont réduites, et la vidéo de sortie conserve cette taille. | VIDEO | Oui | 4 secondes à 6 minutes |
| `target_language` | Langue dans laquelle doubler la parole. (par défaut : `"English"`) | COMBO | Oui | 30 langues |
| `translation` | Mode de production de la traduction : `"auto"` pour la traduction automatique, `"glossary"` pour forcer des traductions fixes, ou `"custom subtitles"` pour fournir vous-même les lignes. | DYNAMIC_COMBO | Oui | `"auto"`<br>`"glossary"`<br>`"custom subtitles"` |
| `dialogue_enhancement` | Augmente le niveau de la voix doublée par rapport à la musique de fond. (par défaut : `"off"`) | COMBO | Oui | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées "glossary"

Ces entrées apparaissent lorsque `translation` est défini sur `"glossary"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `glossary` | Traductions fixes, une par ligne sous la forme `source = target`, jusqu'à 20 lignes. (par défaut : `ComfyUI = ComfyUI`) | STRING | Oui | Jusqu'à 20 lignes |

### Entrées "custom subtitles"

Ces entrées apparaissent lorsque `translation` est défini sur `"custom subtitles"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `subtitles` | Sous-titres SRT dans la langue cible, prononcés mot pour mot au lieu d'être issus d'une traduction automatique. Chaque sous-titre peut durer jusqu'à 15 secondes. | STRING | Oui | Sous-titres SRT, sous-titres jusqu'à 15 secondes |

**Contraintes :**

* La vidéo doit durer entre 4 secondes et 6 minutes, contenir de la parole audible et faire au maximum 1920x1080 en pratique : les vidéos plus grandes sont réduites avant le téléversement et le résultat conserve cette taille réduite.
* Chaque ligne du glossaire doit se présenter sous la forme `source = target` ; les lignes sans source ou sans cible provoquent une erreur, et plus de 20 lignes sont rejetées.
* Les sous-titres personnalisés doivent être un texte SRT non vide, et chaque sous-titre peut durer jusqu'à 15 secondes.

## Sorties

| Nom de sortie | Description | Type de données |
|-------------|-------------|-----------------|
| `VIDEO` | La vidéo doublée, avec les voix des locuteurs traduites et la synchronisation labiale maintenue. | VIDEO |
| `AUDIO` | La nouvelle bande-son seule, y compris la musique de fond et les effets. | AUDIO |
| `subtitles` | Sous-titres du doublage, dans la langue cible. | STRING |
| `source_subtitles` | Sous-titres de la parole d'origine. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoTranslation/fr.md)

---
**Source fingerprint (SHA-256):** `81084363fcb31e3509d5071a409901df974cc07ea21457b827dc6fd1c32b9322`
