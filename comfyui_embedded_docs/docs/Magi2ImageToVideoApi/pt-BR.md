# MAGI-2 Imagem para Vídeo

Anima um primeiro quadro, ou faz a transição de um primeiro quadro para um último quadro, com o modelo MAGI-2. O nó faz upload dos quadros, envia o prompt e as configurações para a API MAGI e retorna um vídeo em 1080p de 4 a 30 segundos com áudio nativo quando `generate_audio` está ativado. O resultado varia entre execuções mesmo quando a seed não é alterada.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `first_frame` | Imagem usada como primeiro quadro do vídeo. | IMAGE | Sim | - |
| `prompt` | Descrição textual do movimento e do conteúdo do vídeo. Deve conter pelo menos um caractere que não seja espaço em branco. Padrão: vazio. | STRING | Sim | Texto multilinha, até 15.000 caracteres |
| `duration` | Duração do vídeo de saída em segundos. Padrão: 5. | INT | Sim | 4 a 30 segundos (passo 1) |
| `aspect_ratio` | Proporção de aspecto do vídeo de saída. Com "auto", usa-se a proporção mais próxima do primeiro quadro e o MAGI-2 estica os quadros para essa proporção. Padrão: auto. | COMBO | Sim | "auto"<br>"16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Resolução do vídeo de saída. | COMBO | Sim | "1080p" |
| `generate_audio` | Define se o vídeo de saída contém uma faixa de áudio nativa. Padrão: true. | BOOLEAN | Sim | true<br>false |
| `seed` | Seed usada para a geração. Alterar a seed executa o nó novamente; os resultados do MAGI-2 variam mesmo com a mesma seed. Padrão: 42. | INT | Sim | 0 a 4294967295 |
| `last_frame` | Imagem usada como último quadro do vídeo. Deixe este campo desconectado para gerar apenas a partir do primeiro quadro. | IMAGE | Não | - |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `video` | O arquivo de vídeo gerado. Inclui uma faixa de áudio quando `generate_audio` está habilitado. | VIDEO |

**Restrições:**

- O prompt é obrigatório; um prompt vazio ou contendo apenas espaços em branco é rejeitado.
- `duration` aceita apenas segundos inteiros, de 4 a 30.
- Com `aspect_ratio` definido como "auto", os quadros são esticados para a proporção mais próxima do primeiro quadro.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ImageToVideoApi/pt-BR.md)

---
**Source fingerprint (SHA-256):** `249b7ddca0219f1ecb2fcab23d54926b0c2ba1b1e6b315b2c3043b3de8d23da6`
