# Google Gemini Text to Dialog

Google Gemini Text to Dialog transforme un script à deux personnes en une seule piste de dialogue avec les modèles TTS Gemini 3.8 de Google. Chaque ligne de `text` correspond à un tour de parole, écrite sous la forme `Name: text` avec les noms des interlocuteurs définis ci-dessous, et un style entre parenthèses après le nom remplace le style de cet interlocuteur pour une ligne. Chacun des deux interlocuteurs dispose de sa propre voix, choisie dans un groupe de langues qui répertorie les voix par accent natif. Le nœud renvoie un seul fichier audio contenant l'intégralité de la conversation.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `model` | Le modèle Gemini de synthèse vocale. Flash-Lite est plus rapide et moins coûteux, mais il peut omettre la fin d'un long texte chinois ou japonais et mal lire de longues listes de nombres. (par défaut : `"gemini-3.8-flash-tts"`) | COMBO | Oui | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | Le script, une ligne par tour de parole sous la forme `Name: text`, en utilisant les deux noms d'interlocuteurs ci-dessous. Un style entre parenthèses après le nom, comme dans `Mara (whispering): text`, s'applique uniquement à cette ligne ; une ligne sans nom poursuit le tour précédent. (par défaut : un exemple de deux lignes avec Speaker 1 et Speaker 2) | STRING | Oui | 1 à 5000 caractères |
| `speaker_1_name` | Le nom qui identifie le premier interlocuteur dans `text`. Il ne doit pas être vide ni contenir `:`, `(` ou `)`. (par défaut : `"Speaker 1"`) | STRING | Oui | Tout texte de 1 à 5000 caractères sans `:`, `(` ou `)` |
| `speaker_1_language` | Regroupe les voix du premier interlocuteur par accent natif ; la sélection d'un groupe affiche un sélecteur `voice`. (par défaut : `"English (US)"`) | DYNAMIC_COMBO | Oui | 53 groupes d'accent, p. ex. `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_1_style` | Le style appliqué à chaque ligne du premier interlocuteur, sauf si la ligne définit le sien. Laisser vide pour le rendu naturel de la voix. (par défaut : vide) | STRING | Non | Tout texte |
| `speaker_2_name` | Le nom qui identifie le second interlocuteur dans `text`. Il doit être différent de `speaker_1_name`, ne doit pas être vide et ne doit pas contenir `:`, `(` ou `)`. (par défaut : `"Speaker 2"`) | STRING | Oui | Tout texte de 1 à 5000 caractères sans `:`, `(` ou `)` |
| `speaker_2_language` | Regroupe les voix du second interlocuteur par accent natif ; la sélection d'un groupe affiche un sélecteur `voice`. (par défaut : `"English (US)"`) | DYNAMIC_COMBO | Oui | 53 groupes d'accent, p. ex. `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_2_style` | Le style appliqué à chaque ligne du second interlocuteur, sauf si la ligne définit le sien. Laisser vide pour le rendu naturel de la voix. (par défaut : vide) | STRING | Non | Tout texte |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées de voix

Chaque groupe de langues d'un interlocuteur ouvre un sélecteur :

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `voice` | La voix utilisée pour cet interlocuteur, répertoriée avec son genre et un ton en un mot, par exemple `Charon (male, informative)`. N'importe quelle voix peut lire d'autres langues ; le groupe définit donc uniquement l'accent dans lequel la voix a été enregistrée. (par défaut : `"Kore (female, firm)"` pour l'interlocuteur 1, `"Charon (male, informative)"` pour l'interlocuteur 2) | COMBO | Oui | Toutes les voix du groupe sélectionné |

**Remarque :** Chaque ligne non vide doit commencer par l'un des deux noms d'interlocuteurs, ou sans aucun nom pour poursuivre le tour précédent ; un script qui commence sans nom est rejeté. Le texte doit contenir au moins une ligne après un nom, un texte de plus de 5 000 caractères est rejeté, et les deux noms doivent être différents, sans tenir compte de la casse.

**Remarque :** Un style par ligne tel que `Mara (dry): text` prévaut sur l'entrée `style` de cet interlocuteur pour cette ligne uniquement ; les lignes sans style entre parenthèses utilisent le `style` de l'interlocuteur. La voix et le style appartiennent à l'interlocuteur, pas au tour de parole ; les deux interlocuteurs conservent donc leur voix sur l'ensemble du script.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `audio` | Le dialogue généré sous la forme d'un seul fichier audio. | AUDIO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToDialog/fr.md)

---
**Source fingerprint (SHA-256):** `172df277fd1b994cc1d5c20a0250b772136622d6c82967cc7ce0467b0c59a0fa`
