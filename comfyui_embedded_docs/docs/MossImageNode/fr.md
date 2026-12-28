# Image MOSS

Le nœud MOSS Image génère une image à partir d’un prompt textuel avec l’API MOSS Image, éventuellement guidé par des boîtes englobantes qui placent des objets et du texte dans la mise en page. Connectez les boîtes du nœud Create Bounding Boxes pour contrôler leur emplacement.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Ce qu’il faut générer. Avec des boîtes englobantes, décrivez ici la scène et le style d’ensemble. Le prompt et les boîtes fonctionnent mieux ensemble en dessous de 10 000 caractères (par défaut : vide). | STRING | Oui | 1 à 32000 caractères |
| `boîtes_englobantes` | Boîtes facultatives provenant de Create Bounding Boxes qui placent des objets ou du texte dans l’image. Les positions sont relatives au canevas ; utilisez donc le rapport d’aspect de l’image. | ARRAY | Non | N/A |
| `modèle` | SFT restitue le texte de manière plus fiable. Base est le modèle avant le fine-tuning, avec un aspect différent (par défaut : `"MOSS-Image-SFT-1.0"`). | COMBO | Oui | `"MOSS-Image-SFT-1.0"`<br>`"MOSS-Image-Base-1.0"` |
| `rapport d’aspect` | Rapport d’aspect de l’image générée (par défaut : `"1:1"`). | COMBO | Oui | `"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `résolution` | Niveau de résolution de sortie. Les tailles 2K ont environ deux fois plus de pixels que les tailles 1K (par défaut : `"1K"`). | COMBO | Oui | `"1K"`<br>`"2K"` |
| `prompt négatif` | Ce qu’il faut moins montrer. Aucun effet à l’échelle de guidage 1 (par défaut : vide). | STRING | Oui | Texte multiligne (jusqu’à 32000 caractères) |
| `amélioration du prompt` | Laisse MOSS réécrire le prompt avec plus de détails, ce qui aide surtout les prompts courts. Les résultats varient alors même avec la même graine. Non utilisé ni facturé lorsque des boîtes englobantes sont connectées (par défaut : False). | BOOLEAN | Oui | False<br>True |
| `graine` | Graine pour la génération (par défaut : 42). | INT | Oui | 0 à 2147483647 |
| `échelle de guidage` | Degré de suivi du prompt. MOSS recommande 3 à 6, davantage pour les prompts courts (par défaut : 3.0). | FLOAT | Oui | 1.0 à 10.0 (pas : 0.1) |
| `étapes` | Moins d’étapes est plus rapide mais moins détaillé. MOSS recommande au moins 50 (par défaut : 50). | INT | Oui | 1 à 100 |
| `filigrane` | Indique s’il faut ajouter un filigrane « AI generated » à l’image (par défaut : False). | BOOLEAN | Oui | False<br>True |

**Note :** Le prompt doit contenir au moins un caractère et les deux prompts sont limités à 32000 caractères. Lorsque des boîtes englobantes sont connectées, le prompt est envoyé comme description de mise en page construite à partir des boîtes, et `prompt_enhance` est ignoré et non facturé.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `IMAGE` | L’image générée. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MossImageNode/fr.md)

---
**Source fingerprint (SHA-256):** `75353d181e379346a63c3f719a308d74aa8c4de1ab0883c9db06f89da5e1c7c9`
