# ByteDance Seed Audio 1.5 Stem Separation

Separe o áudio em uma faixa de vocais, uma faixa de efeitos sonoros e uma faixa de música com o ByteDance Seed Audio 1.5. Funciona melhor em diálogos, filmes e vídeos; músicas costumam ser recusadas pelo filtro de conteúdo da ByteDance.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `audio` | Áudio a separar, de 2 segundos a 6 minutos. Apenas o primeiro canal de uma entrada multicanal é usado. | AUDIO | Sim | 2 segundos a 6 minutos |
| `seed` | A seed controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

**Restrições:**

* O áudio deve ter entre 2 segundos e 6 minutos.
* Áudio multicanal é reduzido ao seu primeiro canal antes do upload; os outros canais são ignorados.
* O nó é interrompido com um erro quando o serviço retorna menos de três faixas, o que acontece quando o filtro de conteúdo recusa a entrada, por exemplo, em muitas músicas.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `vocals` | A faixa isolada de vocais (fala ou canto). | AUDIO |
| `effects` | A faixa isolada de efeitos sonoros. | AUDIO |
| `music` | A faixa isolada de música de fundo. | AUDIO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/pt-BR.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
