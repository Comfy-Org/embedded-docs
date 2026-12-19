# Tripo: Multiview para Modelo

Este nó gera modelos 3D de forma síncrona usando a API do Tripo, processando até quatro imagens que mostram diferentes vistas de um objeto (frontal, esquerda, traseira, direita). Ele exige uma imagem frontal e pelo menos uma vista adicional (esquerda, traseira ou direita) para construir o modelo 3D. Textura, material PBR, qualidade da geometria e formato de saída podem ser controlados a partir do nó.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagem` | Imagem da vista frontal do objeto. | IMAGE | Sim | - |
| `imagem_esquerda` | Imagem da vista esquerda do objeto. | IMAGE | Não | - |
| `imagem_traseira` | Imagem da vista traseira do objeto. | IMAGE | Não | - |
| `imagem_direita` | Imagem da vista direita do objeto. | IMAGE | Não | - |
| `versão_do_modelo` | A versão do modelo a ser usada para a geração. | COMBO | Não | Várias opções disponíveis |
| `orientação` | Configuração de orientação para o modelo 3D (padrão: `"default"`). | COMBO | Não | Várias opções disponíveis |
| `textura` | Gerar mapas de textura. Desativado retorna geometria sem textura e ignora pbr. (padrão: True) | BOOLEAN | Não | - |
| `pbr` | Mapas de material PBR (cor base, metálico, rugosidade, normal). Requer textura. (padrão: True) | BOOLEAN | Não | - |
| `semente_do_modelo` | Semente aleatória para geração do modelo (padrão: 42). | INT | Não | 0 a 2,147,483,647 |
| `semente_da_textura` | Semente aleatória para geração de textura (padrão: 42). | INT | Não | 0 a 2,147,483,647 |
| `qualidade_da_textura` | Nível de qualidade para geração de textura (padrão: `"standard"`). `"detailed"` = texturas HD, `"extreme"` = texturas 8K Ultra. | COMBO | Não | `"standard"`<br>`"detailed"`<br>`"extreme"` |
| `alinhamento_da_textura` | Método usado para alinhar texturas ao modelo (padrão: `"original_image"`). | COMBO | Não | `"original_image"`<br>`"geometry"` |
| `limite_de_faces` | Contagem máxima de faces. -1 permite que o Tripo escolha adaptativamente (cerca de 1.4M de faces na v3.1, 1.9M na v3.5; com geometria detalhada, 2M e 4.7M). O Tripo limita silenciosamente: malhas quad em 150.000. (padrão: -1) | INT | Não | -1 a 5,000,000 |
| `quad` | Saída de malha quad. O Tripo entrega malhas quad como FBX. (padrão: False) | BOOLEAN | Não | - |
| `qualidade_da_geometria` | Nível de qualidade para geração de geometria (padrão: `"standard"`). | COMBO | Não | `"standard"`<br>`"detailed"` |
| `smart_low_poly` | Malha low-poly com topologia limpa e de estilo artesanal (500-20,000 faces, quad 500-10,000). Melhor para objetos simples; objetos complexos podem falhar. (padrão: False) | BOOLEAN | Não | - |
| `auto_size` | Dimensiona modelos texturizados para seu tamanho real em metros. O Tripo armazena o tamanho como a transformação de cena do modelo e o incorpora quando o modelo é convertido, rigado ou retargetado; ignorado sem textura. (padrão: False) | BOOLEAN | Não | - |
| `aumentar resolução` | Aumenta a escala da imagem de entrada antes da geração (no Text to Model, a imagem de conceito gerada). Ganho grande para imagens abaixo de cerca de 256 px, pequeno acima disso. Somente com `model_version` v3.5-20261108. | BOOLEAN | Não | - |

**Observação:** A imagem frontal (`image`) é sempre obrigatória, e pelo menos uma entre `image_left`, `image_back` ou `image_right` também deve ser fornecida. Desativar `texture` também desativa `pbr` automaticamente, já que `pbr` requer textura. Quando `smart_low_poly` está habilitado e `face_limit` não é deixado em -1, `face_limit` deve estar entre 500 e 20,000 para malhas triangulares ou entre 500 e 10,000 para malhas quad.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `arquivo_do_modelo` | Caminho de arquivo ou identificador para o modelo 3D gerado (apenas para compatibilidade com versões anteriores). | STRING |
| `task_id_do_modelo` | Identificador de tarefa para acompanhar o processo de geração do modelo. | MODEL_TASK_ID |
| `GLB` | O modelo como o Tripo retornou: FBX quando `quad` está habilitado, GLB caso contrário. As saídas GLB e FBX trazem o mesmo arquivo. | FILE3DGLB |
| `FBX` | O modelo como o Tripo retornou: FBX quando `quad` está habilitado, GLB caso contrário. As saídas GLB e FBX trazem o mesmo arquivo. | FILE3DFBX |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoMultiviewToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `af8229e009cd175c8d4b49d5aca51c5e097ec5a5e8b68d044939332aa4aed43b`
