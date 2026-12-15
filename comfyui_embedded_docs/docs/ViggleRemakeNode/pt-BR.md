# Viggle Remake

Substitui pessoas em um vídeo por personagens de imagens usando Viggle Remake, mantendo o movimento, a câmera, o timing e o áudio do vídeo. O custo é proporcional à duração do vídeo condutor. Três modos controlam quanto planejamento o modelo realiza antes da edição.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `vídeo` | O vídeo condutor, até 100 MB: 5 a 16 s para normal e planner, 5 a 60 s para agent. A saída é em 24 fps. | VIDEO | Sim | 5 a 16 segundos (planner, normal)<br>5 a 60 segundos (agent) |
| `modo` | planner planeja a edição primeiro, cerca de 736p. normal é o mais barato: 480p, um personagem, e pode alterar o estilo da cena. agent permite que um agente de IA execute toda a edição, cerca de 736p, e aceita vídeos de até 60 s. | DYNAMIC_COMBO | Sim | `"planner"`<br>`"normal"`<br>`"agent"` |

### Entradas do planner

Estas entradas aparecem quando `mode` está definido como `"planner"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `characters` | Até 10 personagens, uma imagem cada, numerados na ordem de conexão. | AUTOGROW | Sim | 1 a 10 imagens |
| `targets` | Uma linha por personagem, em ordem: qual pessoa ele substitui, por exemplo, 'a dançarina de vermelho'. Deixe vazio para substituir a pessoa principal pelo personagem 1; os outros personagens ficam sem uso. Padrão: string vazia. | STRING | Sim | - |
| `seed` | A semente controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da semente. Padrão: 42. | INT | Sim | 0 a 2147483647 |

### Entradas do normal

Estas entradas aparecem quando `mode` está definido como `"normal"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `character` | Substitui a pessoa principal no vídeo. | IMAGE | Sim | - |
| `seed` | A semente controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da semente. Padrão: 42. | INT | Sim | 0 a 2147483647 |

### Entradas do agent

Estas entradas aparecem quando `mode` está definido como `"agent"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `characters` | Até 10 personagens, uma imagem cada, numerados na ordem de conexão. | AUTOGROW | Sim | 1 a 10 imagens |
| `instruction` | Descreva a edição em palavras simples, por exemplo, 'substitua a dançarina de branco pelo primeiro personagem'. Padrão: string vazia. | STRING | Sim | - |
| `seed` | A semente controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da semente. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* Cada entrada de personagem aceita exatamente uma imagem; um lote gera erro. Escolha uma imagem por entrada.
* O vídeo condutor deve ter até 100 MB e de 5 a 16 segundos nos modos `planner` e `normal`, ou de 5 a 60 segundos no modo `agent`.
* No modo `planner`, `targets` precisa de uma linha por personagem conectado; mais linhas do que personagens gera erro. Com `targets` vazio, o personagem 1 substitui a pessoa principal.
* A saída é em 24 fps.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `VIDEO` | O vídeo editado: o vídeo condutor com as pessoas substituídas pelos personagens que você conectou. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleRemakeNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `109b4d91000580f8b13211fd61b91e7b71ccd5483f085e92204dda4aace80c61`
