# Conditionnement vide

Le nœud Empty Conditioning produit un conditionnement vide qui ne contient aucun texte de prompt. Il est destiné aux modèles qui n'utilisent pas de prompt, afin qu'aucun encodeur de texte ne soit nécessaire : connectez sa sortie de conditionnement à un échantillonneur ou à un autre nœud de conditionnement.

## Entrées

Ce nœud ne possède aucune entrée.

## Sorties

| Nom de sortie | Description | Type de données |
|-------------|-------------|-----------|
| `CONDITIONING` | Un conditionnement vide sans embeddings de prompt ni de texte. | CONDITIONING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ConditioningEmpty/fr.md)

---
**Source fingerprint (SHA-256):** `60a4cf85f0244031bb5a218ea95d6c7951b6dfaf7420bd3b13e6bc63bd8ef161`
