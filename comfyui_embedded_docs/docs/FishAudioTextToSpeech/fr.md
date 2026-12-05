# Synthèse vocale Fish Audio

Ce nœud convertit un texte écrit en audio parlé à l'aide des modèles de synthèse vocale Fish Audio. Il prend en charge des repères intégrés au texte : [happy] et [whispering] sur s2.1-pro, (happy) sur s1, ainsi que des [indications] en langage naturel et des balises de mot `<whisper>...</whisper>` sur s3-pro et drama-3. Le dialogue multi-interlocuteurs utilise les balises @Voice1/@Voice2 lorsque plusieurs voix sont connectées. Quatre modèles sont disponibles : s3-pro, drama-3 et s2.1-pro, qui prennent en charge jusqu'à cinq voix et le dialogue multi-interlocuteurs, et s1, qui utilise une voix unique facultative.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `text` | Le texte à convertir en parole. Lorsque deux voix ou plus sont connectées, indiquez les changements d'interlocuteur avec @Voice1, @Voice2, etc. (par défaut : vide) | STRING | Oui | Tout texte non vide |
| `model` | Modèle à utiliser pour la synthèse vocale. | DYNAMIC_COMBO | Oui | `"s3-pro"`<br>`"drama-3"`<br>`"s2.1-pro"`<br>`"s1"` |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats ne sont pas déterministes, quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées s3-pro

Ces entrées apparaissent lorsque le modèle s3-pro est sélectionné.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `voices` | Emplacement extensible : connectez 0 à 5 éléments de voix (`voice0`, `voice1`, ...). Voix pour la synthèse. Laissez vide pour utiliser la voix par défaut. Avec deux voix ou plus, indiquez les changements d'interlocuteur dans le texte avec @Voice1, @Voice2, etc. | FISHAUDIO_VOICE | Non | 0 à 5 voix |
| `speed` | Débit de parole. 1.0 correspond à la normale, <1.0 est plus lent, >1.0 est plus rapide. (par défaut : 1.0) | FLOAT | Oui | 0.5 à 2.0 |
| `volume` | Réglage du volume en décibels. 0 signifie aucun changement. (par défaut : 0.0) | FLOAT | Oui | -10.0 à 10.0 |
| `normalize` | Normalise les nombres et le texte pour l'anglais et le chinois, ce qui améliore la stabilité des nombres et des dates. (par défaut : true) | BOOLEAN | Oui | true / false |

### Entrées drama-3 et s2.1-pro

Ces entrées apparaissent lorsque le modèle `drama-3` ou `s2.1-pro` est sélectionné. Les ensembles de paramètres sont identiques.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `voices` | Emplacement extensible : connectez 0 à 5 éléments de voix (`voice0`, `voice1`, ...). Voix pour la synthèse. Laissez vide pour une voix aléatoire. Avec deux voix ou plus, indiquez les changements d'interlocuteur dans le texte avec @Voice1, @Voice2, etc. | FISHAUDIO_VOICE | Non | 0 à 5 voix |
| `temperature` | Expressivité. Des valeurs plus élevées sont plus variées, des valeurs plus faibles sont plus cohérentes. (par défaut : 0.7) | FLOAT | Oui | 0.0 à 1.0 |
| `top_p` | Diversité via l'échantillonnage nucleus. (par défaut : 0.7) | FLOAT | Oui | 0.01 à 1.0 |
| `speed` | Débit de parole. 1.0 correspond à la normale, <1.0 est plus lent, >1.0 est plus rapide. (par défaut : 1.0) | FLOAT | Oui | 0.5 à 2.0 |
| `volume` | Réglage du volume en décibels. 0 signifie aucun changement. (par défaut : 0.0) | FLOAT | Oui | -10.0 à 10.0 |
| `normalize` | Normalise les nombres et le texte pour l'anglais et le chinois, ce qui améliore la stabilité des nombres et des dates. (par défaut : true) | BOOLEAN | Oui | true / false |

### Entrées s1

Ces entrées apparaissent lorsque le modèle s1 est sélectionné.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `voice` | Voix pour la synthèse. Laissez non connecté pour une voix aléatoire. | FISHAUDIO_VOICE | Non | Voix unique facultative |
| `temperature` | Expressivité. Des valeurs plus élevées sont plus variées, des valeurs plus faibles sont plus cohérentes. (par défaut : 0.7) | FLOAT | Oui | 0.0 à 1.0 |
| `top_p` | Diversité via l'échantillonnage nucleus. (par défaut : 0.7) | FLOAT | Oui | 0.01 à 1.0 |
| `speed` | Débit de parole. 1.0 correspond à la normale, <1.0 est plus lent, >1.0 est plus rapide. (par défaut : 1.0) | FLOAT | Oui | 0.5 à 2.0 |
| `volume` | Réglage du volume en décibels. 0 signifie aucun changement. (par défaut : 0.0) | FLOAT | Oui | -10.0 à 10.0 |
| `normalize` | Normalise les nombres et le texte pour l'anglais et le chinois, ce qui améliore la stabilité des nombres et des dates. (par défaut : true) | BOOLEAN | Oui | true / false |

**Remarque :** L'entrée `text` ne doit pas être vide. Les balises d'interlocuteur (@Voice1, @Voice2, etc.) ne sont pas sensibles à la casse et doivent désigner une voix connectée ; étiqueter une voix qui n'est pas connectée génère une erreur. Lorsque deux voix ou plus sont connectées, le texte doit référencer chaque voix connectée au moins une fois, sinon le nœud signale les balises manquantes. Sur s3-pro, laisser les voix vides utilise la voix par défaut, 1 voix utilise cette voix seule, et 2 voix ou plus activent le dialogue multi-interlocuteurs. Sur drama-3 et s2.1-pro, connecter 0 voix utilise une voix aléatoire, 1 voix utilise cette voix seule, et 2 voix ou plus activent le dialogue multi-interlocuteurs. Sur s1, une voix unique facultative est utilisée et la laisser non connectée utilise une voix aléatoire. Les repères peuvent être placés dans le texte : [happy] et [whispering] sur s2.1-pro, (happy) sur s1, ainsi que des [indications] en langage naturel et des balises de mot `<whisper>...</whisper>` sur s3-pro et drama-3. Les balises de locuteur doivent ouvrir le texte ou suivre un espace, et être suivies d'un caractère non alphabétique (espace, ponctuation ou symbole) ou de la fin du texte ; une lettre ou un souligné juste après le numéro annule la balise, alors qu'un autre chiffre prolonge le numéro (`@Voice12` désigne la voix 12) ; @Voice1 correspond à la première voix connectée, @Voice2 à la seconde, et ainsi de suite.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `audio` | La parole générée sous forme de fichier audio. | AUDIO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioTextToSpeech/fr.md)

---
**Source fingerprint (SHA-256):** `2974c3ccf8a9cabe22886cfd5c16474f5fc680dfb52a6b2e8a79e5d719812ca7`
