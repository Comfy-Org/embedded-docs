# Kling 4.5 Image to Video

Gera um vídeo com áudio que começa em um primeiro frame, termina em um último frame, ou ambos, com duração de 3 a 45 segundos, usando o modelo Kling 4.5. O vídeo assume a proporção do primeiro frame, ou do último frame quando este for o único. Em 480p, o resultado é um rascunho: conecte a saída `draft_id` do nó ao Kling 4.5 Draft to Final para renderizar o mesmo vídeo em 1080p.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | Seletor de modelo. `"kling-4.5-preview"` renderiza rascunhos em 480p ou finais em 1080p, com duração de 3 a 45 segundos. Selecionar um modelo revela suas entradas abaixo. | DYNAMIC_COMBO | Sim | `"kling-4.5-preview"` |

### Entradas do kling-4.5-preview

Estas entradas aparecem quando `model` está definido como `"kling-4.5-preview"`. Pelo menos uma das entradas de frame deve estar conectada.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `first_frame` | Frame opcional em que o vídeo começa. | IMAGE | Não | - |
| `last_frame` | Frame opcional em que o vídeo termina. | IMAGE | Não | - |
| `prompt` | Descrição opcional do movimento. Obrigatória quando apenas `last_frame` está conectado. Refira-se aos frames conectados, em ordem, como `@Image1` e `@Image2`; um `last_frame` conectado sozinho é `@Image1`. Padrão: string vazia. | STRING | Sim | Texto multilinha |
| `resolution` | Resolução do vídeo de saída. Um resultado em 480p é um rascunho: o Kling 4.5 Draft to Final o transforma no mesmo vídeo em 1080p. Padrão: `"480p"`. | COMBO | Sim | `"480p"`<br>`"1080p"` |
| `duration` | Duração do vídeo gerado em segundos. Padrão: 5. | INT | Sim | 3 a 45 |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* Conecte `first_frame`, `last_frame`, ou ambos; pelo menos um frame é obrigatório.
* Quando apenas `last_frame` estiver conectado, um prompt deve ser fornecido.
* Cada frame deve ter pelo menos 300x300 pixels, com uma proporção entre 2:5 e 5:2.
* Um prompt que menciona `@ImageN` gera um erro quando menos de N frames estão conectados.
* Apenas resultados em 480p são rascunhos. Quando `resolution` está definido como `"1080p"`, desconecte a saída `draft_id`; um `draft_id` conectado gera um erro.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O vídeo gerado, baixado do provedor assim que a tarefa for concluída. | VIDEO |
| `draft_id` | ID do Kling de um resultado em 480p. Conecte-o ao Kling 4.5 Draft to Final para renderizar o final em 1080p. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45ImageToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `dfa325f64d7385864852f2d9d415befb884c3cd70d5bc069ce089ce4bdd43f58`
