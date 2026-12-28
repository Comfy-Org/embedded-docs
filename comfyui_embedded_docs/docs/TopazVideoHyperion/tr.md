# Topaz Hyperion Video HDR & Bit Depth

Topaz Hyperion Video HDR & Bit Depth düğümü, Topaz Hyperion ile bir SDR videoyu 10 bit HDR'ye veya 8 bit bir videoyu 10 bit'e dönüştürür. Çözünürlük ve kare hızı aynı kalır.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `video` | Dönüştürülecek giriş videosu. En fazla 9000 kare. | VIDEO | Evet | - |
| `model` | Hyperion dönüştürme modu. `"Hyperion 3 HDR"` SDR videoyu 10 bit HDR'ye (PQ, BT.2020) dönüştürür; `"Hyperion 3 Bit-Depth"` 8 bit videoyu 10 bit'e dönüştürür ve SDR olarak kalmasını sağlar. | DYNAMIC_COMBO | Evet | `"Hyperion 3 HDR"`<br>`"Hyperion 3 Bit-Depth"` |

### Hyperion 3 Bit-Depth Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `banding_removal` | Bantlanma giderme gücü (varsayılan: 0.5). | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |
| `noise_removal` | Gürültü giderme gücü (varsayılan: 0.0). | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |
| `compression_removal` | Sıkıştırma artefaktı giderme gücü (varsayılan: 0.5). | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |

**Önemli Kısıtlar:**

- `"Hyperion 3 HDR"` bir SDR girdisi gerektirir: HDR veya HDR PQ video verilmesi bir hataya neden olur. Ayrıca en az 10 kare gerektirir.
- Giriş videosu en fazla 9000 kareye sahip olabilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `video` | Dönüştürülen video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoHyperion/tr.md)

---
**Source fingerprint (SHA-256):** `463929747a4821c1f120181949abba798d03c9fdffeb2c3b5b310f9831a7dd29`
