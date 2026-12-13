# Meshy: Modeli Canlandır

Bu düğüm, Meshy hizmetini kullanarak önceden riglenmiş bir 3D karaktere kitaplıktan bir animasyon aksiyonu veya bir Video to Motion klibi uygular. Önceki bir rigleme işleminden alınan görev kimliği ile birlikte, kitaplıktan animasyon seçen bir aksiyon kimliğini veya Meshy: Video to Motion düğümünden gelen bir hareket görev kimliğini alır ve animasyonlu modeli hem GLB hem de FBX dosya biçiminde döndürür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `rig_task_id` | Daha önce tamamlanmış bir Meshy karakter rigleme işleminden alınan benzersiz görev kimliği. | MESHY_RIGGED_TASK_ID, STRING | Evet | N/A |
| `action_id` | Uygulanacak animasyon aksiyonunun ID numarası. Kullanılabilir değerlerin listesi için https://docs.meshy.ai/en/api/animation-library adresini ziyaret edin. Yalnızca `motion_task_id` boş olduğunda kullanılır. (varsayılan: 0) | INT | Hayır | 0 - 1264 |
| `motion_task_id` | `action_id` yerine oynatılacak bir Video to Motion klibinin görev kimliği. Rig iki ayaklı (biped) olmalıdır. | MESHY_MOTION_TASK_ID, STRING | Hayır | - |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_file` | Animasyonlu model için bir dize tanımlayıcısı. Bu çıktı yalnızca geriye dönük uyumluluk için sağlanmıştır. | STRING |
| `GLB` | Animasyonlu 3B model dosyası GLB biçiminde. | FILE3DGLB |
| `FBX` | Animasyonlu 3B model dosyası FBX biçiminde. | FILE3DFBX |

**Not:** `motion_task_id` ile seçilen bir klip FBX dosyası olmadan dönebilir; bu durumda `FBX` çıktısı boş olur ve yalnızca GLB döndürülür.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyAnimateModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `7eca28b2c6b8aed95f7aeacdd73abc2c880599d5986eb5a73dbd4bca5fea5682`
