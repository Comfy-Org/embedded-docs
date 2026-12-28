# YuE2 — Encodage des codes audio ACE Music Flash

Le nœud YuE2 Encode ACE Music Flash Audio Codes encode les codes audio produits par ACE Music Flash Generate Music avec l'encodeur de texte YuE2. Il tokenise le style et les paroles avec ces codes audio, puis renvoie le conditionnement YuE2 ainsi que la durée en secondes, à connecter à Empty YuE2 Latent Audio.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `clip` | CLIP issu du checkpoint YuE2. | CLIP | Oui | N/A |
| `conditionnement` | Conditionnement provenant de ACE Music Flash Generate Music. | CONDITIONING | Oui | N/A |
| `style` | Description textuelle du style musical. Prend en charge plusieurs lignes et les prompts dynamiques. | STRING | Oui | Texte multiligne |
| `paroles` | Paroles à encoder. Prend en charge plusieurs lignes et les prompts dynamiques. | STRING | Oui | Texte multiligne |

**Remarque :** L'entrée `conditioning` doit contenir exactement une séquence de codes audio provenant de ACE Music Flash Generate Music, et le CLIP doit provenir d'un checkpoint YuE2 ; sinon, le nœud lève une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `CONDITIONING` | Conditionnement YuE2 construit à partir du style, des paroles et des codes audio d'entrée. | CONDITIONING |
| `secondes` | Durée de la musique encodée en secondes. À connecter à Empty YuE2 Latent Audio. | FLOAT |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/YuE2EncodeAceMusicFlashAudioCodes/fr.md)

---
**Source fingerprint (SHA-256):** `cc0eef8a124e1c62db156bdc9a1434763b034de77e1671e909615aa12d82d8a8`
