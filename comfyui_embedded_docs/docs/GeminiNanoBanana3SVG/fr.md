# Gemini Nano Banana 3 SVG

Le nœud Gemini Nano Banana 3 SVG transforme un design en un SVG calque éditable, modifie un design SVG existant ou en crée un nouveau à partir d'un prompt textuel, en utilisant le mode de calques SVG de Gemini Nano Banana 3.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `images` | Designs facultatifs à convertir ou images de référence, jusqu'à 14. Emplacement extensible : connectez des images à `image_1` jusqu'à `image_14`. | AUTOGROW | Oui | Jusqu'à 14 images |
| `invite` | Décrivez le SVG à créer, ou la conversion et les modifications à appliquer au design d'entrée (par défaut : vide, au moins 1 caractère). | STRING | Oui | Texte multiligne (au moins 1 caractère) |
| `résolution` | Netteté des photos intégrées dans le SVG lorsqu'on zoome ou imprime. Les deux rendent identique à taille normale. | COMBO | Oui | `"1K"`<br>`"2K"` |
| `niveau de réflexion` | Des niveaux plus élevés ajoutent davantage de détails vectoriels mais prennent plus de temps et coûtent plus cher (par défaut : `"MEDIUM"`). | COMBO | Oui | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `graine` | Le modèle ignore la graine. Modifiez-la pour exécuter à nouveau le nœud avec les mêmes entrées (par défaut : 42). | INT | Oui | 0 à 18446744073709551615 |
| `invite système` | Instructions fondamentales qui dictent le comportement de l'IA (par défaut : prompt système d'image Gemini intégré). | STRING | Non | Texte multiligne |

**Remarque :** Le prompt doit contenir au moins un caractère non blanc. `system_prompt` est une entrée avancée ; lorsqu'elle est laissée vide, le nœud n'utilise aucune instruction système au-delà de la valeur par défaut du modèle.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `svg` | Le document SVG calque généré. | SVG |
| `image` | Le rendu propre à Google du design final. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3SVG/fr.md)

---
**Source fingerprint (SHA-256):** `7e245f690130f5086b7f407f774cb5e607c4e5081af0ffaa84cf0901178d4f07`
