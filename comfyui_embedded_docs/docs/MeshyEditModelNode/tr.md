# Meshy: Modeli Düzenle

The Meshy: Edit Model düğümü, Meshy API'sini kullanarak tek cümlelik bir istemden dokusuz bir Meshy modelini yeniden şekillendirir. Sonuç, Texture Model düğümünün olduğu gibi dokulandırabileceği yeni, dokusuz, yüksek poligonlu bir GLB'dir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `meshy_task_id` | Dokusuz bir Meshy modelinin görev kimliği: Text to Model, doku kapalı Image veya Multi-Image to Model ya da önceki bir düzenleme. Dokulu, Smart Topology ve düşük poligonlu modeller reddedilir. Bunlardan birini bağlayın: `meshy_task_id` veya `model_3d`. | MESHY_TASK_ID, STRING | Hayır | N/A |
| `model_3d` | Bir görev kimliği yerine düzenlenecek dokusuz, su geçirmez GLB dosyası; Meshy dokulu dosyaları ve delikli dosyaları reddeder. Bunlardan birini bağlayın: `model_3d` veya `meshy_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Hayır | N/A |
| `reference_images` | Değişikliğin nasıl görünmesi gerektiğini gösteren en fazla 5 görüntü. Büyütülebilir yuva: görüntüleri `image_1` ile `image_5` arasına bağlayın. | AUTOGROW | Hayır | En fazla 5 görüntü |
| `istem` | Şekil değişikliğini tanımlayan tek cümle: bir parçayı ekleyin, kaldırın, büyütün veya yeniden şekillendirin. Modelin tamamı değişebilir. Renk veya malzeme için Texture Model kullanın. | STRING | Evet | 1 ile 600 karakter arası |
| `tohum` | Meshy'ye gönderilmez. Aynı girdilerle düzenlemeyi yeniden çalıştırmak için değiştirin (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** `meshy_task_id` ve `model_3d` değerlerinden tam olarak birini bağlayın. `model_3d` yalnızca GLB dosyalarını kabul eder. Referans görüntüler toplu olarak gönderilebilir; toplam kare sayısı 5 sınırına dahildir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `meshy_task_id` | Düzenlenen modelin görev kimliği; sonraki Meshy düğümleri için. | MESHY_TASK_ID, STRING |
| `GLB` | Dokusuz, yüksek poligonlu GLB. Texture Model bunu olduğu gibi alır; rigleme sınırının üzerindedir, bu nedenle Rig Model bunu reddeder. | FILE3DGLB |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyEditModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `abcdf95c0dfbfed13bad5b789db900b01efe46cbc0118b25ce3e09179f3c8abf`
