# Görüntüyü Kaydır

Bir görüntüyü kenarlardan taşan kısmı karşı kenardan geri gelecek şekilde kaydırır ve isteğe bağlı olarak bir ızgarada yineler; bu, bir dokunun kusursuz biçimde döşenip döşenmediğini kontrol etmek içindir. Bir kenardan çıkan içerik karşı kenardan geri girer.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntü` | Kaydırılacak görüntü. | IMAGE | Evet | Tek görüntü |
| `birim` | Görüntü boyutunun yüzdesi veya piksel cinsinden kaydırma. Bir birim seçildiğinde, ona ait `offset_x` ve `offset_y` girdileri görünür. | DYNAMIC_COMBO | Evet | `"percent"`<br>`"pixels"` |
| `x_tekrarı` | Yan yana birleştirilen kopya sayısı (varsayılan: 1). | INT | Evet | 1 ile 16 arası |
| `y_tekrarı` | Yukarıdan aşağıya birleştirilen kopya sayısı (varsayılan: 1). | INT | Evet | 1 ile 16 arası |

### Yüzde Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `offset_x` | Görüntü genişliğinin yüzdesi olarak yatay kaydırma (varsayılan: 50.0). Uygulandığında tam piksele yuvarlanır. | FLOAT | Evet | -100.0 ile 100.0 arası (adım 1.0) |
| `offset_y` | Görüntü yüksekliğinin yüzdesi olarak dikey kaydırma (varsayılan: 50.0). Uygulandığında tam piksele yuvarlanır. | FLOAT | Evet | -100.0 ile 100.0 arası (adım 1.0) |

### Piksel Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `offset_x` | Piksel cinsinden yatay kaydırma (varsayılan: 0). | INT | Evet | -16384 ile 16384 arası |
| `offset_y` | Piksel cinsinden dikey kaydırma (varsayılan: 0). | INT | Evet | -16384 ile 16384 arası |

**Not:** Yüzde 50'lik bir kaydırma, görüntünün kenarlarını çerçevenin merkezine taşır; bu, dikiş yerlerini aramak için olağan yöntemdir. Birden fazla döşemeyi aynı anda görmek için `repeat_x` ve `repeat_y` değerlerini 1'den büyük ayarlayın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `image` | Yatayda `repeat_x`, dikeyde `repeat_y` kez yinelenen kaydırılmış görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageOffset/tr.md)

---
**Source fingerprint (SHA-256):** `36a6178f329b0dee377e23e2cda7df69483e90a95b1c9b33fb8a9c891d9be8af`
