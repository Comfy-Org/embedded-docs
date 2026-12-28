# Codificação de Texto Qwen Image 2.1

O nó TextEncodeQwenImage21 codifica um prompt e um prompt negativo para o modelo Qwen-Image 2.1, opcionalmente anexando imagens de referência. As imagens de referência são vistas pelo codificador de texto e, quando um VAE está conectado, também são codificadas como latents que são inseridos na sequência, de modo que o condicionamento carrega tanto a instrução de texto quanto a referência visual. O nó retorna condicionamento positivo e negativo junto com um latent vazio dimensionado para a primeira imagem de referência, pronto para ser amostrado.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
| --- | --- | --- | --- | --- |
| `clip` | O codificador de texto do Qwen-Image 2.1 usado para tokenizar e codificar os prompts. | CLIP | Sim | - |
| `prompt` | Prompt de texto descrevendo a imagem a gerar ou a edição a aplicar. Suporta entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `negative_prompt` | Prompt de texto descrevendo o que o resultado deve evitar. Suporta entrada multilinha e prompts dinâmicos. | STRING | Sim | Qualquer texto |
| `vae` | VAE usado para codificar as imagens de referência em latentes de referência. Quando omitido, as imagens de referência condicionam o resultado apenas por meio do codificador de texto. | VAE | Não | - |
| `resolution` | As imagens de referência são redimensionadas para cerca de `resolution` x `resolution` pixels, em múltiplos de 32, preservando a proporção. 0 mantém cada referência em seu próprio tamanho, arredondado para um múltiplo de 32 (padrão: 1024). | INT | Sim | 0 a 4096 (passo 32) |
| `images` | Imagens de referência, vistas pelo codificador de texto e inseridas na sequência como latentes do VAE. Slot expansível: conecte até 16 imagens (`image_1` ... `image_16`). | IMAGE | Não | 0 a 16 imagens |
| `targets` | Número de imagens-alvo geradas juntas em um único latente, para modelos treinados para prever várias imagens alinhadas conjuntamente. (padrão: 1) Esta é uma configuração avançada. | INT | Não | 1 a 16 |

A saída de latente vazio tem o tamanho da primeira imagem de referência conectada, ou de `resolution` quando nenhuma imagem de referência está conectada. Faça a amostragem no latente retornado por este nó: qualquer outro tamanho desloca a edição. Quando um VAE está conectado, os mesmos latentes de referência são anexados tanto ao condicionamento positivo quanto ao negativo, para que uma única etapa do amostrador possa remover ruído de ambos. Quando `targets` é maior que 1, o latente contém essa quantidade de imagens-alvo em um único lote, para modelos treinados para prever várias imagens alinhadas conjuntamente.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `positive` | Condicionamento codificado para o prompt, carregando os latentes de referência quando um VAE está conectado. | CONDITIONING |
| `negative` | Condicionamento codificado para o prompt negativo, com os mesmos latentes de referência. | CONDITIONING |
| `latent` | Latente vazio no tamanho da primeira imagem de referência, ou 1024 x 1024 quando nenhuma imagem de referência está conectada. | LATENT |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeQwenImage21/pt-BR.md)

---
**Source fingerprint (SHA-256):** `4b12d9a6e5b9c54e3d46e6bcb12f35fe57f73720071ed538aaefab665ebad2b2`
