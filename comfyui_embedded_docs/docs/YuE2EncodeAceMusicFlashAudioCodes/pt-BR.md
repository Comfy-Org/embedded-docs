# YuE2 Codificar códigos de áudio do ACE Music Flash

O nó YuE2 Encode ACE Music Flash Audio Codes codifica os códigos de áudio produzidos por ACE Music Flash Generate Music com o codificador de texto YuE2. Ele tokeniza o estilo e a letra junto com esses códigos de áudio e retorna o condicionamento YuE2 mais a duração em segundos, que se conecta ao Empty YuE2 Latent Audio.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
|-----------|-------------|-----------|----------|-------|
| `clip` | CLIP do checkpoint YuE2. | CLIP | Sim | N/A |
| `condicionamento` | Condicionamento do ACE Music Flash Generate Music. | CONDITIONING | Sim | N/A |
| `estilo` | Descrição textual do estilo musical. Suporta várias linhas e prompts dinâmicos. | STRING | Sim | Texto multilinha |
| `letras` | A letra a ser codificada. Suporta várias linhas e prompts dinâmicos. | STRING | Sim | Texto multilinha |

**Nota:** A entrada de condicionamento deve carregar exatamente uma sequência de códigos de áudio do ACE Music Flash Generate Music, e o CLIP deve vir de um checkpoint YuE2; caso contrário, o nó gera um erro.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `CONDITIONING` | Condicionamento YuE2 construído a partir do estilo, da letra e dos códigos de áudio de entrada. | CONDITIONING |
| `segundos` | Duração da música codificada em segundos. Conecte ao Empty YuE2 Latent Audio. | FLOAT |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/YuE2EncodeAceMusicFlashAudioCodes/pt-BR.md)

---
**Source fingerprint (SHA-256):** `cc0eef8a124e1c62db156bdc9a1434763b034de77e1671e909615aa12d82d8a8`
