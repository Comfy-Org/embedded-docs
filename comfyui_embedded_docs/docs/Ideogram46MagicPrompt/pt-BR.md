# Ideogram 4.6 Magic Prompt

O nó Ideogram 4.6 Magic Prompt expande um prompt curto para a legenda JSON estruturada que o Ideogram 4.6 lê, acionando a LoRA de magic prompt da forma como ela foi treinada. Conecte imagens de referência para escrever uma legenda de instrução de edição; a primeira imagem é a que está sendo editada. A legenda é retornada como uma string JSON de linha única para um codificador de texto executado sem a LoRA.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `clip` | Qwen3-VL-8B com a LoRA de magic prompt aplicada. Codifique a legenda com o codificador de texto sem a LoRA. | CLIP | Sim | N/A |
| `prompt` | O prompt curto a ser expandido, ou a solicitação de edição quando imagens de referência estiverem conectadas. Suporta entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `width` | Largura da saída. Apenas sua proporção é usada, e somente quando nenhuma imagem de referência estiver conectada. Sem `width` e `height`, a passada de legenda escolhe o enquadramento por conta própria. | INT | Não | 16 a 16384 (passo: 16) |
| `height` | Altura da saída. Apenas sua proporção é usada, e somente quando nenhuma imagem de referência estiver conectada. | INT | Não | 16 a 16384 (passo: 16) |
| `seed` | A seed usada para amostrar a legenda (padrão: 0). | INT | Sim | 0 a 18446744073709551615 |
| `max_length` | Número máximo de tokens gerados por passada de legenda (padrão: 2048). Entrada avançada. | INT | Sim | 1 a 32768 |
| `temperature` | Temperatura de amostragem; 0 usa decodificação gulosa (padrão: 0.7). Os padrões são as configurações de amostragem da LoRA. Entrada avançada. | FLOAT | Sim | 0.0 a 2.0 (passo: 0.01) |
| `top_k` | Corte de amostragem top-k (padrão: 20). Entrada avançada. | INT | Sim | 0 a 1000 |
| `top_p` | Corte de amostragem top-p (padrão: 0.8). Entrada avançada. | FLOAT | Sim | 0.0 a 1.0 (passo: 0.01) |
| `images` | Imagens de referência expansíveis; a primeira é a imagem que está sendo editada e a ordem corresponde à cadeia ReferenceLatent. | AUTOGROW | Não | 0 a 50 imagens |

**Observação:** A proporção de `width` e `height` é reduzida aos menores termos e limitada entre 1:6 e 6:1, a faixa na qual a LoRA foi treinada. Sem imagens de referência, o nó consulta o modelo duas vezes: uma vez para um resumo estruturado na proporção solicitada, depois para a legenda JSON, então `max_length` se aplica a cada passada.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `caption` | A legenda JSON estruturada como uma string de linha única. Sem imagens de referência, ela carrega `high_level_description` e `compositional_deconstruction`; com imagens de referência, ela carrega `instruction_caption` com as listas de alterações e de itens que devem permanecer iguais. | STRING |

## Restrições e Limitações

- O nó gera um erro quando o modelo não retorna JSON válido. Escolha outra seed ou aumente `max_length`.
- Com imagens de referência, a proporção da tela de destino informada pelo modelo não é lida: o tamanho da saída vem do latent.
- O texto no objeto permanece como seu próprio elemento, e os campos `bbox` são descartados dos elementos de uma legenda de texto para imagem; os demais campos retornados pelo modelo são mantidos.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/pt-BR.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
