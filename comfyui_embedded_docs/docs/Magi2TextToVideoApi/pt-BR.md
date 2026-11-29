# MAGI-2 Texto para Vídeo

Gera um vídeo a partir de um prompt de texto com o modelo MAGI-2. O nó envia o prompt e as configurações selecionadas para a API do MAGI e retorna um vídeo em 1080p de 4 a 30 segundos com áudio nativo quando `generate_audio` está ativado. O resultado varia entre execuções mesmo quando a `seed` não é alterada.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `prompt` | Descrição textual do vídeo a ser gerado. Deve conter pelo menos um caractere que não seja espaço em branco. Padrão: vazio. | STRING | Sim | Texto multilinha, até 15.000 caracteres |
| `duration` | Duração do vídeo de saída em segundos. Padrão: 5. | INT | Sim | 4 a 30 segundos (passo 1) |
| `aspect_ratio` | Proporção de tela do vídeo de saída. Padrão: 16:9. | COMBO | Sim | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Resolução do vídeo de saída. | COMBO | Sim | "1080p" |
| `generate_audio` | Indica se o vídeo de saída contém uma faixa de áudio nativo. Padrão: true. | BOOLEAN | Sim | true<br>false |
| `seed` | Semente usada para geração. Alterar a semente executa o nó novamente; os resultados do MAGI-2 variam mesmo com a mesma semente. Padrão: 42. | INT | Sim | 0 a 4294967295 |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `video` | O arquivo de vídeo gerado. Inclui uma faixa de áudio quando `generate_audio` está habilitado. | VIDEO |

**Restrições:**

- O prompt é obrigatório; um prompt vazio ou contendo apenas espaços em branco é rejeitado.
- `duration` aceita apenas segundos inteiros, de 4 a 30.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2TextToVideoApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `02ac46f508842236ee20904b31cd9fdf665fac9a14eb2bc0a7245170f5f71157`
