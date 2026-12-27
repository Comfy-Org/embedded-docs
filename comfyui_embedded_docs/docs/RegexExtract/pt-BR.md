# Extração por Regex

O nó RegexExtract pesquisa padrões em texto usando expressões regulares. Ele pode encontrar a primeira correspondência, todas as correspondências, grupos específicos das correspondências ou todos os grupos em várias correspondências. O nó oferece suporte a várias flags de regex para sensibilidade a maiúsculas/minúsculas, correspondência multilinha e comportamento dotall.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `string` | O texto de entrada no qual buscar padrões | STRING | Sim | - |
| `regex_pattern` | O padrão de expressão regular a ser pesquisado | STRING | Sim | - |
| `modo` | O modo de extração determina quais partes das correspondências são retornadas (padrão: "First Match") | COMBO | Sim | "First Match"<br>"All Matches"<br>"First Group"<br>"All Groups" |
| `ignorar_maiusculas_minusculas` | Se deve ignorar maiúsculas/minúsculas ao fazer a correspondência (padrão: True) | BOOLEAN | Não | - |
| `multilinha` | Se deve tratar a string como várias linhas (padrão: False) | BOOLEAN | Não | - |
| `dotall` | Se o ponto (.) corresponde a novas linhas (padrão: False) | BOOLEAN | Não | - |
| `indice_grupo` | O índice do grupo de captura a extrair ao usar os modos de grupo (padrão: 1) | INT | Não | 0-100 |

**Nota:** Ao usar os modos "First Group" ou "All Groups", o parâmetro `group_index` especifica qual grupo de captura será extraído. O grupo 0 representa a correspondência inteira, enquanto os grupos 1+ representam os grupos de captura numerados no seu padrão de regex. No modo "All Groups", as correspondências sem grupos de captura são ignoradas, portanto o grupo 0 com um padrão sem grupos de captura não retorna entradas.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `output` | O texto extraído com base no modo e nos parâmetros selecionados | STRING |
| `correspondências` | Cada valor extraído como uma lista, com uma entrada por correspondência ou por grupo de captura selecionado nos modos de grupo. No modo "All Matches", se o padrão contiver grupos de captura, cada entrada é o primeiro grupo de captura daquela correspondência em vez da correspondência completa. No modo "All Groups", as correspondências sem grupos de captura são ignoradas, portanto um padrão sem grupos de captura retorna uma lista vazia mesmo com `group_index` igual a 0. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RegexExtract/pt-BR.md)

---
**Source fingerprint (SHA-256):** `f2227f2dba0f418bddf5d15460661e84ec5e0d70face892b5bc3dcaee2c090a1`
