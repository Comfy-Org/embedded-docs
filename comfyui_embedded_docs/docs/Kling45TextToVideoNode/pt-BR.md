# Kling 4.5 Text to Video

Gera um vídeo com áudio a partir de um prompt de texto com o modelo Kling 4.5. Em 480p, o resultado é um rascunho: conecte a saída `draft_id` do nó ao Kling 4.5 Draft to Final para renderizar o mesmo vídeo em 1080p.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | Seletor de modelo. `"kling-4.5-preview"` renderiza rascunhos em 480p ou finais em 1080p, com duração de 3 a 45 segundos. Selecionar um modelo revela suas entradas abaixo. | DYNAMIC_COMBO | Sim | `"kling-4.5-preview"` |

### Entradas do kling-4.5-preview

Essas entradas aparecem quando `model` está definido como `"kling-4.5-preview"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Descrição textual do vídeo a ser gerado. Deve conter pelo menos um caractere. | STRING | Sim | Texto multilinha |
| `resolution` | Resolução do vídeo de saída. Um resultado em 480p é um rascunho: o Kling 4.5 Draft to Final o transforma no mesmo vídeo em 1080p. Padrão: `"480p"`. | COMBO | Sim | `"480p"`<br>`"1080p"` |
| `aspect_ratio` | Proporção de aspecto do vídeo de saída. Padrão: `"16:9"`. | COMBO | Sim | `"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"21:9"`<br>`"4:3"`<br>`"3:4"` |
| `duration` | Duração do vídeo gerado em segundos. Padrão: 5. | INT | Sim | 3 a 45 |
| `seed` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

**Restrições e comportamento:**

* Apenas resultados em 480p são rascunhos. Quando `resolution` está definido como `"1080p"`, desconecte a saída `draft_id`; um `draft_id` vinculado gera um erro.
* A saída `draft_id` identifica a tarefa para que um resultado em 480p possa ser renderizado posteriormente em 1080p pelo Kling 4.5 Draft to Final.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `video` | O vídeo gerado, baixado do provedor assim que a tarefa for concluída. | VIDEO |
| `draft_id` | ID Kling de um resultado em 480p. Conecte-o ao Kling 4.5 Draft to Final para renderizar o final em 1080p. | STRING |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45TextToVideoNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `564dac82fd84aba9fc4716c8d0eb0e1256e5cd7947e644ee12e18c18731045f6`
