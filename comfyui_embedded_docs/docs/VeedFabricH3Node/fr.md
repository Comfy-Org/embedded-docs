# VEED Fabric H3

Transformez une image fixe et une piste vocale en une vidéo parlante avec synchronisation labiale grâce à VEED Fabric H3. Le prompt peut diriger les gestes, les objets, l’émotion et le mouvement de caméra ; la vidéo conserve le ratio d’aspect de l’image et dure aussi longtemps que l’audio.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | Image avec un visage clairement visible. La vidéo conserve son ratio d’aspect. | IMAGE | Oui | - |
| `audio` | Parole à synchroniser avec les lèvres, de 1 à 14 secondes. Détermine la durée de la vidéo. | AUDIO | Oui | 1 à 14 secondes |
| `prompt` | Facultatif. Décrivez ce que vous souhaitez voir : gestes, objets, émotion et un seul mouvement de caméra, par exemple `Lifts the mug, takes a sip, then keeps talking. Static camera.` N’écrivez pas les paroles prononcées. (par défaut : `""`) | STRING | Oui | - |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats sont non déterministes quel que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |
| `resolution` | Côté court de la vidéo. Le modèle effectue le rendu en 768p ; les résolutions 1080p et 2k sont agrandies à partir de celle-ci. (par défaut : `"768p"`) | COMBO | Oui | `"768p"`<br>`"1080p"`<br>`"2k"` |

**Contraintes :**

* L’image doit mesurer au moins 128 pixels sur le côté court, avec un ratio d’aspect compris entre 1:4 et 4:1.
* La piste vocale doit durer entre 1 et 14 secondes ; elle détermine la durée de la vidéo.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo parlante : l’image d’entrée animée pour correspondre à la piste vocale. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabricH3Node/fr.md)

---
**Source fingerprint (SHA-256):** `529b07cda009100b29bbc5bb3ee14fca2f8301eb51ddfc0f5f3fba5233eb0ec3`
