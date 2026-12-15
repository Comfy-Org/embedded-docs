# Trellis2 Üst Örnekleme Aşaması

Bu düğüm, bir şekil latentini yüksek çözünürlüklü seyrek koordinatlara yükseltir ve hedef çözünürlükte ikinci şekil aşaması örnekleme geçişini hazırlar. Modelin üretim sırasında kullanabilmesi için koşullandırmaya aşama başına meta verileri ekler.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `positive` | Üst örnekleme aşaması şekil meta verilerinin eklendiği pozitif koşullandırma. | CONDITIONING | Evet | |
| `negative` | Üst örnekleme aşaması şekil meta verilerinin eklendiği negatif koşullandırma. | CONDITIONING | Evet | |
| `shape_latent` | İlk şekil aşaması KSampler'ından alınan şekil latent çıktısı. | LATENT | Evet | |
| `vae` | Şekil latentini çözerek yüksek çözünürlüklü seyrek koordinatlar elde etmek için kullanılan Trellis2 VAE. | VAE | Evet | |
| `target_resolution` | Üst örneklenmiş şeklin voksel çözünürlüğü. Daha yüksek = daha fazla ayrıntı, daha fazla VRAM. Varsayılan: 1024. | INT | Evet | 1024 - 2048 (adım: 128) |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `positive` | Üst örnekleme aşaması şekil meta verileri eklenmiş pozitif koşullandırma. | CONDITIONING |
| `negative` | Üst örnekleme aşaması şekil meta verileri eklenmiş negatif koşullandırma. | CONDITIONING |
| `latent` | İkinci şekil aşaması örnekleme geçişi için hedef çözünürlükte hazırlanmış, üst örneklenmiş koordinatları, örnek başına koordinat sayılarını ve koordinat çözünürlüğü meta verilerini taşıyan sıfırla doldurulmuş latent. | LATENT |

## 64 çözünürlüklü şekil latentinin kullanımı

Yapı kod çözücüsü 32 veya 64 çözünürlüklü bir voksel ızgarası sağlar. `Trellis2ShapeStage` bu ızgarayı ilk şekil örnekleme geçişini hazırlamak için kullanır. `Trellis2UpsampleStage`, ilk örnekleyicinin ürettiği şekil latentine dört yukarı örnekleme bloğu uygular; 32 çözünürlükten 512’lik, 64 çözünürlükten ise 1024’lük bir ızgara elde edilir. Düğüm koordinat ölçeğini 512’de sabit tutar; bu, 1024’lük ızgarada hatalı koordinat nicemlemesine ve ağın bozulmasına yol açabilir. 512 ve 1024, döndürülen latent ızgarasının değil, ara seyrek koordinat ızgarasının boyutlarıdır. ComfyUI v0.43.1'de döndürülen latent, nominal koordinat ızgarası çözünürlüğünü `target_resolution // 16` olarak kaydeder (örneğin 1024 → 64).

64 çözünürlüklü iş akışında `Trellis2UpsampleStage` düğümünü ve ikinci şekil örnekleme geçişini atlayın. İlk şekil örnekleyicisinin LATENT çıkışını `VaeDecodeShapeTrellis.samples` girişine, uygun TRELLIS.2 VAE’yi ise `VaeDecodeShapeTrellis.vae` girişine bağlayın. Yukarı örneklemeyi atlamak sonucu değiştirebilir. Doğrudan çözümleme yine çok yoğun bir ağ üretebilir; yoğun bellek kullanan işlemlerden önce gerekirse poligon sayısını azaltın. Yalnızca geometri testi, doku üretiminin, UV işlemenin veya 4K bake işleminin başarılı olduğunu göstermez. Koordinat ölçeği uyuşmazlığının bildirilen bellek yetersizliği (OOM) hatasının tek nedeni olduğu kanıtlanmamıştır.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/tr.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
