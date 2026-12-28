# Topaz Video Enhance

Topaz Video Enhance düğümü, bir videoyu Topaz Starlight veya Astra modeliyle FullHD ya da 4K'ya ölçeklendirir ve kare enterpolasyonuyla hareketini yumuşatabilir. Bir `upscaler_model`, bir `interpolation_model` veya her ikisini seçin; düğüm videoyu Topaz API'sine gönderir ve iyileştirilmiş sonucu döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | İşlenecek giriş videosu. | VIDEO | Evet | - |
| `upscaler_model` | Videoyu ölçeklendirmek için kullanılan model. Her seçenek aşağıda kendi alt parametrelerini gösterir; `"Disabled"` seçildiğinde ölçeklendirme kapatılır ve yalnızca kare enterpolasyonu kalır. | DYNAMIC_COMBO | Evet | `"Starlight 2.7"`<br>`"Starlight Fast 3"`<br>`"Astra 2"`<br>`"Disabled"` |
| `interpolation_model` | Kare enterpolasyonu için kullanılan model. `"Disabled"` seçildiğinde enterpolasyon kapatılır. | DYNAMIC_COMBO | Evet | `"Disabled"`<br>`"apo-8"` |

Aşağıdaki bölümler, devre dışı bırakılmamış her seçenek için gösterilen alt parametreleri listeler.

### Starlight 2.7 Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `upscaler_resolution` | Ölçeklendirmenin hedef çıkış çözünürlüğü. 4K, 2000 giriş karesiyle sınırlıdır. | COMBO | Evet | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `sharpness` | Ölçeklendirmenin keskinliği; daha düşük değerler daha yumuşak bir görünüm verir (varsayılan: 5). | INT | Evet | 1 ile 5 arası |

### Starlight Fast 3 Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `upscaler_resolution` | Ölçeklendirmenin hedef çıkış çözünürlüğü. | COMBO | Evet | `"FullHD (1080p)"`<br>`"4K (2160p)"` |

### Astra 2 Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `upscaler_resolution` | Ölçeklendirmenin hedef çıkış çözünürlüğü. Astra 2, 1500 giriş karesiyle sınırlıdır. | COMBO | Evet | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `creativity` | 0 kaynağa sadık kalır, 1 en fazla yeni ayrıntı ekler (varsayılan: 0.5). | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.1) |
| `prompt` | Talimat vermek yerine videoda ne olduğunu betimleyin (varsayılan: boş). | STRING | Evet | Çok satırlı metin |
| `sharp` | Ölçeklendirmeden önce kaynağın keskinliği: 0 bulanıklaştırır, 0.5 değiştirmeden bırakır, 1 keskinleştirir (varsayılan: 0.5). Gelişmiş ayar. | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |
| `realism` | Sonucu fotoğrafik gerçekçiliğe doğru çeker; 0 model varsayılanını kullanır (varsayılan: 0.0). Gelişmiş ayar. | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |

### apo-8 Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `interpolation_frame_rate` | Çıkış kare hızı (varsayılan: 60). | INT | Evet | 15 ile 240 arası |
| `interpolation_slowmo` | Giriş videosuna uygulanan ağır çekim faktörü. Örneğin 2, çıkışı iki kat daha yavaş yapar ve süreyi iki katına çıkarır (varsayılan: 1). Gelişmiş ayar. | INT | Evet | 1 ile 16 arası |
| `interpolation_duplicate` | Girişte yinelenen kareleri analiz eder ve bunları kaldırır (varsayılan: False). Gelişmiş ayar. | BOOLEAN | Evet | False<br>True |
| `interpolation_duplicate_threshold` | Yinelenen kareler için algılama hassasiyeti (varsayılan: 0.01). Gelişmiş ayar. | FLOAT | Evet | 0.001 ile 0.1 arası (adım: 0.001) |

**Önemli Kısıtlamalar:**

- `upscaler_model` veya `interpolation_model` değerlerinden en az biri etkin olmalıdır; ikisi de `"Disabled"` ise düğüm bir hata verir.
- `"Starlight Fast 3"` ve `"Astra 2"` HDR videoları desteklemez. `"Starlight 2.7"` kullanın veya bir SDR video bağlayın.
- `"Starlight 2.7"`, `"4K (2160p)"` değerinde 2000 giriş karesiyle sınırlıdır.
- `"Astra 2"` 1500 giriş karesiyle sınırlıdır ve `prompt` parametresi en fazla 2000 karakter kabul eder.
- `"FullHD (1080p)"` çıktının kısa kenarını 1080 piksel, uzun kenarını 1920 piksel ile sınırlar; `"4K (2160p)"` ise bunları 2160 ve 3840 piksel ile sınırlar. Çıktı, giriş en boy oranını korur, bu sınırlara sığacak şekilde ölçeklenir ve genişliği ile yüksekliği çift sayılara yuvarlanır.
- Çeşitli parametreler (`sharp`, `realism`, `interpolation_slowmo`, `interpolation_duplicate`, `interpolation_duplicate_threshold`) arayüzde gelişmiş olarak işaretlenmiştir ve varsayılan olarak gizlenebilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Seçilen ölçeklendirme ve enterpolasyon filtreleri uygulandıktan sonraki iyileştirilmiş video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoEnhanceV3/tr.md)

---
**Source fingerprint (SHA-256):** `6b426bd071edcaeced19fe66cb78807f50fd8e50a2ad61a0a6239b052557b0f2`
