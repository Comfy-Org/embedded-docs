# Kling 4.5 Draft to Final

Renderiza um rascunho Kling 4.5 480p como o mesmo vídeo em 1080p, com as mesmas cenas, movimento e áudio. Forneça a saída `draft_id` de uma execução Kling 4.5 de Texto para Vídeo ou Imagem para Vídeo em 480p, ou um ID de rascunho colado. Cada execução é cobrada novamente à taxa de 1080p pela duração do rascunho.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `model` | Seletor de modelo. `"kling-4.5-preview"` finaliza rascunhos em 1080p. Selecionar um modelo revela suas entradas abaixo. | DYNAMIC_COMBO | Sim | `"kling-4.5-preview"` |

### Entradas do kling-4.5-preview

Essas entradas aparecem quando `model` está definido como `"kling-4.5-preview"`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `draft_id` | A saída `draft_id` de uma execução Kling 4.5 de Texto para Vídeo ou Imagem para Vídeo em 480p, ou um ID de rascunho colado. Defina o controle de seed desse nó de Texto para Vídeo ou Imagem para Vídeo como fixo antes de gerar o rascunho; alterar o controle depois não restaura a seed revisada, portanto a próxima execução gera um novo rascunho em vez de reutilizar o que você revisou. Somente um rascunho gerado por esta conta nos últimos 14 dias pode ser finalizado. Padrão: string vazia. | STRING | Sim | - |
| `resolution` | Resolução do vídeo final renderizado. O Kling 4.5 Draft to Final renderiza apenas 1080p. | COMBO | Sim | `"1080p"` |

**Restrições e comportamento:**

* O `draft_id` deve ser uma string não vazia.
* Somente um rascunho gerado pela conta atual nos últimos 14 dias pode ser finalizado.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|---------------|-----------|---------------|
| `video` | O vídeo gerado, baixado do provedor assim que a tarefa for concluída. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
