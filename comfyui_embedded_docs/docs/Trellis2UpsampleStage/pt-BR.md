# Estágio de ampliação Trellis2

Este nó faz upscale de um latent de forma para coordenadas esparsas de alta resolução e prepara a segunda passagem de amostragem do estágio de forma na resolução alvo. Ele anexa metadados por estágio ao condicionamento para que o modelo possa consumi-los durante a geração.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `positive` | O condicionamento positivo ao qual os metadados de forma do estágio de upsampling são anexados. | CONDITIONING | Sim | |
| `negative` | O condicionamento negativo ao qual os metadados de forma do estágio de upsampling são anexados. | CONDITIONING | Sim | |
| `shape_latent` | O latent de forma gerado como saída pelo primeiro KSampler do estágio de forma. | LATENT | Sim | |
| `vae` | O VAE Trellis2 usado para decodificar o latent de forma em coordenadas esparsas de alta resolução. | VAE | Sim | |
| `target_resolution` | Resolução de voxel da forma ampliada. Maior = mais detalhe, mais VRAM. Padrão: 1024. | INT | Sim | 1024 - 2048 (passo 128) |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `positive` | Condicionamento positivo com os metadados de forma do estágio de upsampling anexados. | CONDITIONING |
| `negative` | Condicionamento negativo com os metadados de forma do estágio de upsampling anexados. | CONDITIONING |
| `latent` | Latent preenchido com zeros, preparado para a segunda passagem de amostragem do estágio de forma na resolução alvo, carregando as coordenadas ampliadas, as contagens de coordenadas por amostra e os metadados de resolução de coordenadas. | LATENT |

## Uso de um latente de forma com resolução 64

O decodificador de estrutura fornece uma grade de voxels com resolução 32 ou 64. `Trellis2ShapeStage` usa essa grade para preparar a primeira etapa de amostragem da forma. `Trellis2UpsampleStage` aplica quatro blocos de upsampling ao latente de forma produzido pelo primeiro amostrador, gerando uma grade de 512 a partir da resolução 32 ou de 1024 a partir da resolução 64. O nó usa uma escala fixa de coordenadas de 512; numa grade de 1024, isso pode quantizar as coordenadas incorretamente e corromper a malha. 512 e 1024 são os tamanhos da grade intermediária de coordenadas esparsas, não da grade do latente retornado. No ComfyUI v0.43.1, o latente retornado registra uma resolução nominal da grade de coordenadas de `target_resolution // 16` (por exemplo, 1024 → 64).

Em um fluxo com resolução 64, pule `Trellis2UpsampleStage` e a segunda etapa de amostragem da forma. Conecte a saída LATENT do primeiro amostrador de forma a `VaeDecodeShapeTrellis.samples` e o VAE TRELLIS.2 apropriado a `VaeDecodeShapeTrellis.vae`. Pular o upsampling pode alterar o resultado. A decodificação direta ainda pode gerar uma malha muito densa; reduza seus polígonos se necessário antes das operações que exigem muita memória. Testes apenas de geometria não validam a geração de texturas, o processamento UV ou o baking em 4K. A diferença de escala não foi comprovada como a única causa do erro de falta de memória (OOM) relatado.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/pt-BR.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
