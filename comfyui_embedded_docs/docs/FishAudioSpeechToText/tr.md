# Fish Audio Konuşmadan Metne

Bu düğüm, Fish Audio konuşmadan metne dönüştürme hizmetini kullanarak sesi metne dönüştürür. Sesin dilini otomatik olarak algılar ve isteğe bağlı olarak kelime düzeyinde zaman damgalı segmentleri JSON olarak döndürebilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `ses` | Transkribe edilecek ses. | AUDIO | Evet | — |
| `dil` | ISO 639-1 dil ipucu (ör. 'en', 'zh'). Dil yine de otomatik olarak algılanır. Varsayılan: "" (boş dize). | STRING | Hayır | Herhangi bir ISO 639-1 dil kodu, ör. `en`, `zh`; otomatik algılama için boş dize |
| `precise_timestamps` | Kelime düzeyinde zaman damgalı segmentler döndürür. Varsayılan: false. | BOOLEAN | Hayır | True veya False |
| `model` | Konuşmadan metne dönüştürme için kullanılacak model. (varsayılan: "transcribe-2-pro") | COMBO | Hayır | `"transcribe-2-pro"`<br>`"transcribe-1-pro"` |

Not: `language` parametresi yalnızca bir ipucudur — dil her zaman ses dosyasından otomatik olarak algılanır. `precise_timestamps` false olduğunda (varsayılan), kelime düzeyinde zaman damgaları döndürülmez; true olduğunda çıktı segmentleri kelime düzeyinde zaman damgaları içerir. `model` bileşeninin varsayılan değeri `"transcribe-2-pro"`; bir API isteminde `model` belirtilmezse `"transcribe-1-pro"` kullanılır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `text` | Transkribe edilen metin. | STRING |
| `language_code` | Ses için algılanan ISO 639-1 dil kodu. | STRING |
| `segments_json` | Transkripsiyon segmentlerini içeren JSON dizesi. `precise_timestamps` etkinleştirildiğinde kelime düzeyinde zaman damgalarını içerir. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioSpeechToText/tr.md)

---
**Source fingerprint (SHA-256):** `669372ff29eff2f1a5237c8d9d77aa68fc46bd8abb81ca74c5d83ae42d6da52d`
