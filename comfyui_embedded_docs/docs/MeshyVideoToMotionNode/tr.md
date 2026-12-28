# Meshy: Videodan Harekete

Meshy: Video to Motion düğümü, Meshy API'sini kullanarak tek bir kişinin videosunu, Meshy: Animate Model düğümünün bir 3B karaktere uygulayabileceği bir hareket klibine dönüştürür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Hareket klibine dönüştürülecek tek kişilik video. Tüm vücudu kadraja girecek şekilde tek bir kişiyi çekin. | VIDEO | Evet | 2 ile 60 saniye arası |

**Not:** Video 2 ile 60 saniye uzunluğunda ve her iki kenarı 300 ile 4096 piksel arasında olmalıdır; aksi halde düğüm bir hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `motion_task_id` | Oluşturulan hareket klibinin görev kimliği; Meshy: Animate Model düğümü için. | MESHY_MOTION_TASK_ID, STRING |
| `GLB` | Hareket klibi GLB dosyası olarak. | FILE3DGLB |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyVideoToMotionNode/tr.md)

---
**Source fingerprint (SHA-256):** `a4a464aec6f834e4b06eb21a5d266f09b5b46264d54efcf6ae417607da54802f`
