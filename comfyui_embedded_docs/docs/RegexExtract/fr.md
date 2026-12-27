# Extraire par Regex

Le nœud RegexExtract recherche des motifs dans un texte à l'aide d'expressions régulières. Il peut trouver la première correspondance, toutes les correspondances, des groupes spécifiques parmi les correspondances, ou tous les groupes sur plusieurs correspondances. Le nœud prend en charge divers drapeaux regex pour la sensibilité à la casse, la correspondance multiligne et le comportement dotall.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `chaîne` | Texte d'entrée dans lequel rechercher des motifs | STRING | Oui | - |
| `motif_regex` | Motif d'expression régulière à rechercher | STRING | Oui | - |
| `mode` | Le mode d'extraction détermine quelles parties des correspondances sont renvoyées (par défaut : "First Match") | COMBO | Oui | "First Match"<br>"All Matches"<br>"First Group"<br>"All Groups" |
| `insensible_à_la_casse` | Indique s'il faut ignorer la casse lors de la correspondance (par défaut : True) | BOOLEAN | Non | - |
| `multiligne` | Indique s'il faut traiter la chaîne comme plusieurs lignes (par défaut : False) | BOOLEAN | Non | - |
| `dotall` | Indique si le point (.) correspond aux retours à la ligne (par défaut : False) | BOOLEAN | Non | - |
| `index_groupe` | Indice du groupe de capture à extraire lors de l'utilisation des modes de groupe (par défaut : 1) | INT | Non | 0-100 |

**Remarque :** Lorsque vous utilisez les modes "First Group" ou "All Groups", le paramètre `group_index` spécifie quel groupe de capture extraire. Le groupe 0 représente la correspondance entière, tandis que les groupes 1+ représentent les groupes de capture numérotés dans votre motif regex. En mode "All Groups", les correspondances sans groupe de capture sont ignorées : le groupe 0 avec un motif sans groupe de capture ne renvoie aucune entrée.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `output` | Texte extrait selon le mode et les paramètres sélectionnés | STRING |
| `correspondances` | Chaque valeur extraite sous forme de liste, avec une entrée par correspondance, ou par groupe de capture sélectionné dans les modes de groupe. En mode "All Matches", si le motif contient des groupes de capture, chaque entrée correspond au premier groupe de capture de cette correspondance plutôt qu'à la correspondance complète. En mode "All Groups", les correspondances sans groupe de capture sont ignorées : un motif sans groupe de capture renvoie donc une liste vide même avec `group_index` à 0. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RegexExtract/fr.md)

---
**Source fingerprint (SHA-256):** `f2227f2dba0f418bddf5d15460661e84ec5e0d70face892b5bc3dcaee2c090a1`
