# Google Gemini Text to Speech

O Google Gemini Text to Speech transforma texto escrito em áudio falado com os modelos Gemini 3.8 TTS do Google. O texto é falado palavra por palavra, até 5.000 caracteres, e tags inline como `<laugh>`, `<sigh>` ou `<short pause>` são executadas como sons. A interpretação é definida separadamente com `style`, e a voz é escolhida em um grupo de idioma que lista as vozes por sotaque nativo. O nó retorna um único arquivo de áudio.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model` | O modelo Gemini de conversão de texto em fala. O Flash-Lite é mais rápido e mais barato, mas pode omitir o final de textos longos em chinês ou japonês e ler incorretamente longas listas de números. (padrão: `"gemini-3.8-flash-tts"`) | COMBO | Sim | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | O texto a ser falado, lido palavra por palavra. Tags como `<laugh>`, `<sigh>` ou `<short pause>` são executadas como sons, enquanto uma direção como "cheerfully" é lida em voz alta, então coloque direções em `style`. (padrão: "Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time.") | STRING | Sim | 1 a 5000 caracteres |
| `language` | Agrupa as vozes por sotaque nativo. Selecionar um grupo revela um seletor `voice` com as vozes gravadas naquele idioma. (padrão: `"English (US)"`) | DYNAMIC_COMBO | Sim | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | Como a fala deve ser entregue, por exemplo "warm and calm" ou "whispering". Deixe vazio para a entrega natural da voz. (padrão: vazio) | STRING | Não | Qualquer texto |
| `seed` | A `seed` controla se o nó deve ser reexecutado; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas de voz

Selecionar um grupo de idioma acima abre um seletor:

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `voice` | A voz usada para a fala, listada com seu gênero e um tom de uma palavra, por exemplo `Kore (female, firm)`. Qualquer voz pode ler outros idiomas, então uma voz English (US) falando chinês mantém seu sotaque. (padrão: `"Kore (female, firm)"` para English (US)) | COMBO | Sim | Todas as vozes do grupo selecionado |

**Nota:** Cada grupo de idioma lista suas próprias vozes, de 2 para Amharic a mais de 300 para English (US); o seletor mostra o grupo que você selecionou, e o conjunto completo é de 2.150 vozes. A entrada `text` não deve estar vazia, e textos com mais de 5.000 caracteres são rejeitados.

**Nota:** Tags dentro de `text` são executadas como sons, mas todo o resto é falado, incluindo palavras que parecem uma direção. Palavras de estilo pertencem a `style`, que é passado ao modelo como a instrução de estilo de fala e removido antes do envio.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `audio` | A fala gerada como um arquivo de áudio. | AUDIO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/pt-BR.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
