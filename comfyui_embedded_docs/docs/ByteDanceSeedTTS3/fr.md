# ByteDance Seed TTS 3.0

Le nœud ByteDance Seed TTS 3.0 transforme le texte en parole grâce au service ByteDance Seed TTS 3.0. Il propose 538 voix capables de parler 119 langues et dialectes et renvoie la parole générée avec les sous-titres SRT. Les balises de direction écrites entre crochets, telles que [laughs] ou [whispering], modifient la manière dont les mots qui les suivent sont prononcés.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texte` | Le texte à prononcer, jusqu’à 10 000 caractères. Les balises de direction entre crochets telles que `[excited]`, `[whispering]`, `[laughs]` ou `[sighs]` modifient la prononciation à partir de l’endroit où elles apparaissent et ne sont jamais lues à voix haute. (par défaut : "[happy] Welcome to ComfyUI! [laughs] Let's make something amazing together today.") | STRING | Oui | Jusqu’à 10 000 caractères |
| `voix` | La voix qui lit le texte. Chaque voix peut parler toutes les langues. (par défaut : "Ryan (Male, English, American)") | COMBO | Oui | 538 voix intégrées |
| `langue` | Définit l’accent ou le dialecte de la parole ; cela ne traduit pas le texte. `"auto"` détecte la langue à partir du texte. (par défaut : "auto") | COMBO | Oui | "auto"<br>119 langues et dialectes |
| `vitesse` | Multiplicateur de vitesse de parole. (par défaut : 1.0) | FLOAT | Oui | 0.5 à 2.0 (pas : 0.05) |
| `volume` | Multiplicateur de volume de sortie. (par défaut : 1.0) | FLOAT | Oui | 0.5 à 2.0 (pas : 0.05) |
| `hauteur` | Décalage de hauteur en demi-tons. (par défaut : 0) | INT | Oui | -12 à 12 |
| `markdown_filter` | Supprime la syntaxe Markdown telle que # et ** afin qu’elle ne soit pas lue à voix haute. (par défaut : true) | BOOLEAN | Oui | True<br>False |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

**Remarque :** Le texte doit contenir quelque chose à prononcer en dehors des balises. Un texte composé uniquement de balises échoue avec une erreur, et un texte de plus de 10 000 caractères est rejeté avant l’envoi de la requête. La parole est renvoyée sous forme d’audio MP3 à 24 kHz. Les sous-titres utilisent le format SRT avec un sous-titre par phrase ; ils sont vides pour les langues que le service ne sous-titre pas, et ils sont supprimés lorsque les minutages renvoyés s’arrêtent plus de cinq secondes avant la fin de l’audio ; un écart plus court laisse un SRT qui ne couvre que la partie minutée. Si le service s’arrête avant la fin du texte, le nœud lève une erreur vous demandant de découper le texte en parties plus courtes. Le prix affiché est basé sur le nombre de caractères dans `text`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `audio` | La parole générée. | AUDIO |
| `subtitles` | Sous-titres SRT avec un sous-titre par phrase, ou une chaîne vide lorsqu’aucun sous-titre n’est disponible. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedTTS3/fr.md)

---
**Source fingerprint (SHA-256):** `3b06d701ffcf0f93ef329773c57713a7e5827e687fa88861549314e492db8ecf`
