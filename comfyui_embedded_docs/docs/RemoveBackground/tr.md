# Arka Planı Kaldır

## Genel Bakış

Remove Background düğümü, bir giriş görüntüsünün ana öznesini arka plandan ayıran bir ön plan maskesi oluşturur. Görüntüyü analiz etmek ve ön plan öğelerini vurgulayan bir maske üretmek için bir arka plan kaldırma modeli kullanır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `arka_plan_kaldırma_modeli` | Maskeyi oluşturmak için kullanılan arka plan kaldırma modeli | BACKGROUND_REMOVAL_MODEL | Evet | N/A |
| `görsel` | Arka planın kaldırılacağı giriş görüntüsü | IMAGE | Evet | N/A |
| `resolution` | Görüntünün çıkarım öncesinde yeniden boyutlandırıldığı kare boyut. Modelin eğitildiği boyutu kullanın, örneğin BiRefNet için 1024, BiRefNet_HR için 2048. Gelişmiş seçenek (varsayılan: 1024). | INT | Hayır | 256 ile 4096 arası (adım 32) |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `mask` | Oluşturulan ön plan maskesi | MASK |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RemoveBackground/tr.md)

---
**Source fingerprint (SHA-256):** `d756a39e427266373464f98990c670891be3836ef851709574a00301f87fe0f6`
