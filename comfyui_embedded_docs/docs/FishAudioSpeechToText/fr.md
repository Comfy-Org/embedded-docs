# Conversion parole en texte Fish Audio

Ce nœud transcrit l'audio en texte à l'aide du service de transcription parole-texte de Fish Audio. Il détecte automatiquement la langue de l'audio et peut éventuellement renvoyer des segments horodatés au niveau des mots au format JSON.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `audio` | Audio à transcrire. | AUDIO | Oui | — |
| `language` | Indication de langue ISO 639-1 (p. ex. 'en', 'zh'). La langue est détectée automatiquement dans tous les cas. Par défaut : "" (chaîne vide). | STRING | Non | Tout code de langue ISO 639-1, p. ex. `en`, `zh` ; chaîne vide pour la détection automatique |
| `precise_timestamps` | Renvoie des segments horodatés au niveau des mots. Par défaut : false. | BOOLEAN | Non | True ou False |
| `model` | Modèle à utiliser pour la transcription parole-texte. (par défaut : "transcribe-2-pro") | COMBO | Non | `"transcribe-2-pro"`<br>`"transcribe-1-pro"` |

Remarque : le paramètre `language` n'est qu'une indication — la langue est toujours détectée automatiquement à partir de l'audio. Lorsque `precise_timestamps` est false (la valeur par défaut), les horodatages au niveau des mots ne sont pas renvoyés ; lorsque la valeur est true, les segments de sortie incluent des horodatages au niveau des mots. Le widget `model` vaut `"transcribe-2-pro"` par défaut ; si un prompt API omet `model`, c'est `"transcribe-1-pro"` qui est utilisé.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `text` | Le texte transcrit. | STRING |
| `language_code` | Le code de langue ISO 639-1 détecté pour l'audio. | STRING |
| `segments_json` | Chaîne JSON contenant les segments de transcription. Inclut des horodatages au niveau des mots lorsque `precise_timestamps` est activé. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioSpeechToText/fr.md)

---
**Source fingerprint (SHA-256):** `669372ff29eff2f1a5237c8d9d77aa68fc46bd8abb81ca74c5d83ae42d6da52d`
