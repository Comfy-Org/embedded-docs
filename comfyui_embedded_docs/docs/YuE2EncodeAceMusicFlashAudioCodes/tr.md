# YuE2 ACE Music Flash Ses Kodlarını Kodla

YuE2 Encode ACE Music Flash Audio Codes düğümü, ACE Music Flash Generate Music tarafından üretilen ses kodlarını YuE2 metin kodlayıcısıyla kodlar. Stili ve şarkı sözlerini bu ses kodlarıyla birlikte belirteçlere ayırır ve YuE2 koşullandırması ile saniye cinsinden süreyi döndürür; bu çıktı Empty YuE2 Latent Audio düğümüne bağlanır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `clip` | YuE2 kontrol noktasından alınan CLIP. | CLIP | Evet | N/A |
| `koşullandırma` | ACE Music Flash Generate Music çıktısından alınan koşullandırma. | CONDITIONING | Evet | N/A |
| `stil` | Müzikal stilin metin açıklaması. Birden çok satırı ve dinamik istemleri destekler. | STRING | Evet | Çok satırlı metin |
| `şarkı sözleri` | Kodlanacak şarkı sözleri. Birden çok satırı ve dinamik istemleri destekler. | STRING | Evet | Çok satırlı metin |

**Not:** `conditioning` girdisi, ACE Music Flash Generate Music çıktısından tam olarak bir ses kodu dizisi taşımalıdır ve CLIP bir YuE2 kontrol noktasından gelmelidir; aksi halde düğüm bir hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `CONDITIONING` | Stil, şarkı sözleri ve girdi ses kodlarından oluşturulan YuE2 koşullandırması. | CONDITIONING |
| `saniye` | Kodlanan müziğin saniye cinsinden süresi. Bunu Empty YuE2 Latent Audio düğümüne bağlayın. | FLOAT |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/YuE2EncodeAceMusicFlashAudioCodes/tr.md)

---
**Source fingerprint (SHA-256):** `cc0eef8a124e1c62db156bdc9a1434763b034de77e1671e909615aa12d82d8a8`
