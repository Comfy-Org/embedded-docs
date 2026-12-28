# Meshy: Vídeo para Movimento

O nó Meshy: Video to Motion converte um vídeo de uma pessoa em um clipe de movimento que o nó Meshy: Animate Model pode aplicar a um personagem 3D, usando a API da Meshy.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `vídeo` | O vídeo de uma pessoa a ser convertido em um clipe de movimento. Filme uma pessoa com o corpo inteiro no enquadramento. | VIDEO | Sim | 2 a 60 segundos |

**Nota:** O vídeo deve ter de 2 a 60 segundos e entre 300 e 4096 pixels em cada lado; caso contrário, o nó gera um erro.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-----------|-----------|
| `motion_task_id` | ID da tarefa do clipe de movimento gerado, para o nó Meshy: Animate Model. | MESHY_MOTION_TASK_ID, STRING |
| `GLB` | O clipe de movimento como um arquivo GLB. | FILE3DGLB |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyVideoToMotionNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `a4a464aec6f834e4b06eb21a5d266f09b5b46264d54efcf6ae417607da54802f`
