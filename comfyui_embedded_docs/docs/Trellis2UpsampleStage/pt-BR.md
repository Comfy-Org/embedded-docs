# Estágio de ampliação Trellis2

Este nó prepara a segunda passagem de amostragem da forma na resolução de destino. A partir do latente de forma já amostrado, ele aumenta a resolução das coordenadas esparsas e adiciona os metadados da etapa ao condicionamento.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `positive` | O condicionamento positivo ao qual os metadados de forma do estágio de upsampling são anexados. | CONDITIONING | Sim | |
| `negative` | O condicionamento negativo ao qual os metadados de forma do estágio de upsampling são anexados. | CONDITIONING | Sim | |
| `shape_latent` | A saída LATENT do primeiro `KSampler` da etapa de forma. | LATENT | Sim | |
| `vae` | O VAE de forma do TRELLIS.2 que decodifica o latente de forma em coordenadas esparsas. | VAE | Sim | |
| `target_resolution` | Resolução da grade de voxels após o upsampling. Valores mais altos podem aumentar o nível de detalhe e exigem mais VRAM. O valor padrão é 1024. | INT | Sim | 1024 - 2048 (passo 128) |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `positive` | Condicionamento positivo com os metadados de forma do estágio de upsampling anexados. | CONDITIONING |
| `negative` | Condicionamento negativo com os metadados de forma do estágio de upsampling anexados. | CONDITIONING |
| `latent` | Latente preenchido com zeros para a segunda passagem de amostragem da forma. Contém as coordenadas quantizadas, a quantidade de coordenadas por amostra e a resolução nominal da grade. | LATENT |

## Alternativa para uma resolução de estrutura de 64

`VaeDecodeStructureTrellis2` gera uma grade de voxels com resolução de 32 ou 64. `Trellis2ShapeStage` usa essa grade para preparar a primeira passagem de amostragem da forma. `Trellis2UpsampleStage` aplica quatro blocos de upsampling ao latente de forma resultante. Cada bloco dobra a resolução, de modo que a grade intermediária de coordenadas esparsas passa de 32 para 512 ou de 64 para 1024.

No ComfyUI v0.43.1, o nó quantiza as coordenadas com uma escala de entrada fixa de 512. Na grade de 1024, isso pode levar as coordenadas para fora do intervalo previsto e corromper a malha. O latente de saída registra `target_resolution // 16` como resolução nominal da grade (64 para uma resolução de destino de 1024).

1. Pule `Trellis2UpsampleStage` e a segunda passagem de amostragem da forma.
2. Conecte a saída LATENT do primeiro `KSampler` da etapa de forma diretamente a `VaeDecodeShapeTrellis.samples`.
3. Conecte o mesmo VAE de forma do TRELLIS.2 a `VaeDecodeStructureTrellis2.vae` e a `VaeDecodeShapeTrellis.vae`.

Pular o upsampling pode alterar o resultado. A decodificação direta ainda pode gerar uma malha muito densa. Se necessário, reduza o número de polígonos antes de realizar operações que consomem muita memória.

O teste se limitou à geometria. A geração de texturas, o processamento de UVs e o baking em 4K não foram testados e ainda podem esgotar a memória disponível. Não foi demonstrado que a diferença de escala seja a única causa do erro de falta de memória (OOM) relatado.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
