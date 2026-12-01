# ByteDance Seed Audio 1.5 Stem Separation

Séparez l’audio en une piste vocale, une piste d’effets sonores et une piste de musique avec ByteDance Seed Audio 1.5. Il donne les meilleurs résultats sur les dialogues, les films et les vidéos ; les chansons sont souvent refusées par le filtre de contenu de ByteDance.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `audio` | Audio à séparer, de 2 secondes à 6 minutes. Seul le premier canal d’une entrée multicanal est utilisé. | AUDIO | Oui | 2 secondes à 6 minutes |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quel que soit le seed. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

**Contraintes :**

* L’audio doit durer entre 2 secondes et 6 minutes.
* L’audio multicanal est réduit à son premier canal avant l’envoi ; les autres canaux sont ignorés.
* Le nœud s’arrête avec une erreur lorsque le service renvoie moins de trois pistes, ce qui se produit lorsque le filtre de contenu refuse l’entrée, par exemple pour de nombreuses chansons.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `vocals` | La piste vocale isolée (parole ou chant). | AUDIO |
| `effects` | La piste d’effets sonores isolée. | AUDIO |
| `music` | La piste de musique de fond isolée. | AUDIO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/fr.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
