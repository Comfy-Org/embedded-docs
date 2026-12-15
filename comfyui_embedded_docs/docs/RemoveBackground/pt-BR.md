# Remover Fundo

## Visão geral

O nó Remove Background gera uma máscara de primeiro plano que separa o assunto principal do fundo de uma imagem de entrada. Ele usa um modelo de remoção de fundo para analisar a imagem e produzir uma máscara que destaca os elementos do primeiro plano.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo_remoção_fundo` | Modelo de remoção de fundo usado para gerar a máscara | BACKGROUND_REMOVAL_MODEL | Sim | N/A |
| `imagem` | Imagem de entrada da qual remover o fundo | IMAGE | Sim | N/A |
| `resolution` | Tamanho quadrado para o qual a imagem é redimensionada antes da inferência. Use o tamanho com que o modelo foi treinado, por exemplo 1024 para BiRefNet e 2048 para BiRefNet_HR. Opção avançada (valor padrão: 1024). | INT | Não | 256 a 4096 (passo 32) |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `mask` | Máscara de primeiro plano gerada | MASK |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RemoveBackground/pt-BR.md)

---
**Source fingerprint (SHA-256):** `d756a39e427266373464f98990c670891be3836ef851709574a00301f87fe0f6`
