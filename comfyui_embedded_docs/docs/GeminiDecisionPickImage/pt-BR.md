# Google Gemini Decision (Pick Image)

Escolha a melhor imagem de um lote. Conecte `index` a Get Image from Batch para manter a imagem escolhida, para que o restante do fluxo de trabalho seja executado apenas na seleção.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo` | Modelo a usar (padrão: `"gemini-decision-2"`). | COMBO | Sim | `"gemini-decision-2"`<br>`"gemini-decision-1"` |
| `pergunta` | Qual imagem escolher (padrão: "Which image best matches the prompt in text? If there is no text, which image has the best quality?"). | STRING | Sim | 1 a 5000 caracteres |
| `imagens` | As imagens dentre as quais escolher, como um lote ou um único lote de quadros. | IMAGE | Sim | 2 a 64 imagens |
| `texto` | Texto sobre o qual a pergunta se refere, como o prompt a partir do qual as imagens foram geradas, com até 20000 caracteres. | STRING | Não | Até 20000 caracteres |

O nó precisa de 2 a 64 imagens e gera um erro com uma única imagem. Conecte `text` quando a escolha precisar seguir um prompt em vez de apenas a qualidade da imagem.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `índice` | Posição da imagem escolhida no lote, começando em 0. | INT |
| `confiança` | Confiança na escolha, entre 0 e 1. | FLOAT |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiDecisionPickImage/pt-BR.md)

---
**Source fingerprint (SHA-256):** `cca94f4065d6e418d0858a3e36eb2b2f8a60a69ee748c871dfb2c1a1c10bbbbe`
