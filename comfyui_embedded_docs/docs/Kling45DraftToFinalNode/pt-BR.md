# Kling 4.5 Draft to Final

Renderiza um rascunho do Kling 4.5 em 480p como o mesmo vídeo em 1080p, com os mesmos planos, movimento e áudio. Forneça a saída `draft_id` de uma execução do Kling 4.5 Text to Video ou Image to Video em 480p, ou um ID de rascunho colado. Cada execução é cobrada novamente à taxa de 1080p pela duração do rascunho.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | Seletor de modelo. `"kling-4.5-preview"` finaliza rascunhos em 1080p. Selecionar um modelo revela suas entradas abaixo. | DYNAMIC_COMBO | Sim | `"kling-4.5-preview"` |

### Entradas do kling-4.5-preview

Estas entradas aparecem quando `model` está definido como `"kling-4.5-preview"`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | A saída `draft_id` de uma execução do Kling 4.5 Text to Video ou Image to Video em 480p, ou um ID de rascunho colado. Defina o controle de seed desse nó como fixo antes de gerar o rascunho; alterar o controle depois não restaura a seed revisada, de modo que a próxima execução gera um novo rascunho em vez de reutilizar aquele que você revisou. Um rascunho pode ser finalizado por 14 dias. Padrão: string vazia. | STRING | Sim | - |
| `resolution` | Resolução do vídeo final renderizado. O Kling 4.5 Draft to Final renderiza apenas 1080p. | COMBO | Sim | `"1080p"` |

**Restrições e comportamento:**

* O `draft_id` deve ser uma string não vazia.
* Um rascunho pode ser finalizado por 14 dias após ser criado.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `video` | O vídeo gerado, baixado do provedor assim que a tarefa for concluída. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
