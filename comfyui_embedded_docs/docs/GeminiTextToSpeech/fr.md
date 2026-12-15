# Google Gemini Text to Speech

Google Gemini Text to Speech transforme du texte écrit en audio parlé avec les modèles Gemini 3.8 TTS de Google. Le texte est prononcé mot pour mot, jusqu’à 5000 caractères, et les balises en ligne telles que `<laugh>`, `<sigh>` ou `<short pause>` sont interprétées comme des sons. Le rendu est défini séparément avec `style`, et la voix est choisie dans un groupe de langues qui liste les voix par accent natif. Le nœud renvoie un seul fichier audio.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model` | Le modèle Gemini de synthèse vocale. Flash-Lite est plus rapide et moins coûteux, mais il peut sauter la fin d’un long texte en chinois ou en japonais et mal lire de longues listes de nombres. (par défaut : `"gemini-3.8-flash-tts"`) | COMBO | Oui | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | Le texte à prononcer, lu mot pour mot. Les balises telles que `<laugh>`, `<sigh>` ou `<short pause>` sont interprétées comme des sons, tandis qu’une indication comme « cheerfully » est lue à voix haute ; placez donc les indications dans `style`. (par défaut : "Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time.") | STRING | Oui | 1 à 5000 caractères |
| `language` | Regroupe les voix par accent natif. La sélection d’un groupe révèle un sélecteur `voice` avec les voix enregistrées dans cette langue. (par défaut : `"English (US)"`) | DYNAMIC_COMBO | Oui | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | Comment la réplique doit être rendue, par exemple « chaleureux et calme » ou « en chuchotant ». Laisser vide pour le rendu naturel de la voix. (par défaut : vide) | STRING | Non | Texte quelconque |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quel que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées de voix

La sélection d’un groupe de langues ci-dessus ouvre un sélecteur :

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `voice` | La voix utilisée pour la réplique, listée avec son genre et un ton en un mot, par exemple `Kore (female, firm)`. Toute voix peut lire d’autres langues ; ainsi, une voix English (US) qui lit du chinois conserve son accent. (par défaut : `"Kore (female, firm)"` pour English (US)) | COMBO | Oui | Toutes les voix du groupe sélectionné |

**Remarque :** Chaque groupe de langues liste ses propres voix, de 2 pour l’amharique à plus de 300 pour English (US) ; le sélecteur affiche le groupe que vous avez choisi, et l’ensemble complet compte 2 150 voix. L’entrée `text` ne doit pas être vide, et un texte de plus de 5 000 caractères est rejeté.

**Remarque :** Les balises à l’intérieur de `text` sont interprétées comme des sons, mais tout le reste est prononcé, y compris les mots qui ressemblent à une indication. Les mots de style doivent être placés dans `style`, qui est transmis au modèle comme instruction de rendu et retiré avant l’envoi.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `audio` | La parole générée sous forme de fichier audio. | AUDIO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/fr.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
