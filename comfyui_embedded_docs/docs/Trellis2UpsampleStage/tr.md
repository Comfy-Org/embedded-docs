# Trellis2 Üst Örnekleme Aşaması

Bu düğüm, hedef çözünürlükte ikinci şekil örnekleme geçişini hazırlar. İlk geçişte elde edilen şekil latentini kullanarak seyrek koordinat ızgarasının çözünürlüğünü artırır ve aşamaya ait meta verileri koşullandırmaya ekler.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `positive` | Üst örnekleme aşaması şekil meta verilerinin eklendiği pozitif koşullandırma. | CONDITIONING | Evet | |
| `negative` | Üst örnekleme aşaması şekil meta verilerinin eklendiği negatif koşullandırma. | CONDITIONING | Evet | |
| `shape_latent` | Şekil aşamasındaki ilk `KSampler` düğümünün LATENT çıkışı. | LATENT | Evet | |
| `vae` | Şekil latentini seyrek koordinatlara dönüştüren TRELLIS.2 şekil VAE’si. | VAE | Evet | |
| `target_resolution` | Üst örnekleme sonrası şeklin voksel çözünürlüğü. Daha yüksek değerler ayrıntıyı artırabilir ve daha fazla VRAM gerektirir. Varsayılan değer 1024’tür. | INT | Evet | 1024 - 2048 (adım: 128) |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `positive` | Üst örnekleme aşaması şekil meta verileri eklenmiş pozitif koşullandırma. | CONDITIONING |
| `negative` | Üst örnekleme aşaması şekil meta verileri eklenmiş negatif koşullandırma. | CONDITIONING |
| `latent` | İkinci şekil örnekleme geçişi için sıfırlarla doldurulmuş latent. Nicemlenmiş koordinatları, örnek başına koordinat sayısını ve ızgaranın nominal çözünürlüğünü içerir. | LATENT |

## Yapı çözünürlüğü 64 olduğunda uygulanabilecek geçici çözüm

`VaeDecodeStructureTrellis2`, çözünürlüğü 32 veya 64 olan bir voksel ızgarası üretir. `Trellis2ShapeStage` bu ızgarayı kullanarak ilk şekil örnekleme geçişini hazırlar. `Trellis2UpsampleStage`, elde edilen şekil latentine dört üst örnekleme bloğu uygular. Her blok çözünürlüğü iki katına çıkardığından ara aşamadaki seyrek koordinat ızgarasının çözünürlüğü 32’den 512’ye veya 64’ten 1024’e yükselir.

ComfyUI v0.43.1’de düğüm, koordinatları nicemlerken giriş ölçeğini 512’de sabit tutar. Bu nedenle 1024’lük ızgarada koordinatlar beklenen aralığın dışına çıkabilir ve çokgen ağ bozulabilir. Döndürülen latentte ızgaranın nominal çözünürlüğü `target_resolution // 16` olarak kaydedilir (hedef çözünürlük 1024 ise 64).

1. `Trellis2UpsampleStage` düğümünü ve ikinci şekil örnekleme geçişini atlayın.
2. Şekil aşamasındaki ilk `KSampler` düğümünün LATENT çıkışını doğrudan `VaeDecodeShapeTrellis.samples` girişine bağlayın.
3. Aynı TRELLIS.2 şekil VAE’sini hem `VaeDecodeStructureTrellis2.vae` hem de `VaeDecodeShapeTrellis.vae` girişine bağlayın.

Üst örneklemeyi atlamak sonucu değiştirebilir. Doğrudan kod çözme işlemi yine de çok yoğun bir çokgen ağ üretebilir. Gerekirse yüksek bellek tüketen işlemlerden önce çokgen sayısını azaltın.

Yalnızca geometri test edildi. Doku üretimi, UV işleme ve 4K bake işlemi test edilmedi. Bu aşamalarda bellek yine de yetersiz kalabilir. Bildirilen yetersiz bellek (OOM) hatasının tek nedeninin koordinat ölçeği uyuşmazlığı olduğu kanıtlanmadı.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/tr.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
