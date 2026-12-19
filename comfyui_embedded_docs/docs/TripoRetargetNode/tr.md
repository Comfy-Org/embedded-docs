# Tripo: Riglenmiş Modeli Yeniden Hedefle

TripoRetargetNode, mevcut bir riglenmiş 3B modele önceden ayarlanmış bir animasyon uygular. Daha önce riglenmiş bir modelin görev kimliğini alır, Tripo API'sine bir retarget isteği gönderir ve ortaya çıkan animasyonlu dosyayı indirir. Animasyonlu model GLB veya FBX olarak döndürülebilir; isteğe bağlı mesh geometrisi ve isteğe bağlı yerinde oynatma ile.

> **Not:** Tripo, görev kayıtlarını sunucularında 7 gün saklar (1 Aralık 2026'dan itibaren geçerli). Bu süreden eski bir görev kimliği artık çözümlenemez, bu nedenle kaydedilmiş bir iş akışını bu süreden sonra yeniden çalıştırmak bu düğümde başarısız olur. Devam etmek için yeni bir görev kimliği oluşturmak üzere önceki Tripo düğümünü yeniden çalıştırın veya zaten indirdiğiniz modeli **Tripo: Model İçe Aktar** ile yeniden içe aktarın.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `orijinal_model_görev_id` | Retarget işlemi uygulanacak, daha önce riglenmiş 3B modelin görev kimliği. Başvurulan görev bir rig görevi olmalıdır. | RIG_TASK_ID | Evet | - |
| `animasyon` | Riglenmiş modele uygulanacak animasyon ön ayarı. `preset:*` animasyonları her iki rig modeliyle de çalışır. `preset:biped:*` animasyonları model v1.0-20240301'den rigler için yapılmıştır; bir v2.5 rig yalnızca chop, climb, dive, fall, hurt, idle, jump, run, shoot, slash, turn ve walk animasyonlarını kabul eder. | COMBO | Evet | `"preset:idle"`<br>`"preset:walk"`<br>`"preset:run"`<br>`"preset:dive"`<br>`"preset:climb"`<br>`"preset:jump"`<br>`"preset:slash"`<br>`"preset:shoot"`<br>`"preset:hurt"`<br>`"preset:fall"`<br>`"preset:turn"`<br>`"preset:quadruped:walk"`<br>`"preset:hexapod:walk"`<br>`"preset:octopod:walk"`<br>`"preset:serpentine:march"`<br>`"preset:aquatic:march"`<br>artı kullanıcı arayüzünde gösterilen ek `"preset:biped:*"` seçenekleri |
| `out_format` | Çıktı dosyası biçimi; sonuç eşleşen çıktıya gelir. (varsayılan: glb) | COMBO | Hayır | `"glb"`<br>`"fbx"` |
| `export_with_geometry` | Dışa aktarmaya mesh'i dahil et; kapalıyken yalnızca animasyonlu iskelet dışa aktarılır. (varsayılan: True) | BOOLEAN | Hayır | True<br>False |
| `animate_in_place` | Animasyonu kök yer değiştirmesi olmadan yerinde oynat. (varsayılan: False) | BOOLEAN | Hayır | True<br>False |
| `auth_token_comfy_org` | Comfy.org API erişimi için kimlik doğrulama belirteci (gizli parametre). | AUTH_TOKEN_COMFY_ORG | Hayır | - |
| `api_key_comfy_org` | Comfy.org hizmeti erişimi için API anahtarı (gizli parametre). | API_KEY_COMFY_ORG | Hayır | - |
| `unique_id` | İşlemi izlemek için benzersiz tanımlayıcı (gizli parametre). | UNIQUE_ID | Hayır | - |

Not: `preset:*` grubundaki animasyonlar her iki rig modeliyle de çalışır. `preset:biped:*` grubundaki animasyonlar model v1.0-20240301'den rigler için yapılmıştır; bir v2.5 rig yalnızca chop, climb, dive, fall, hurt, idle, jump, run, shoot, slash, turn ve walk animasyonlarını kabul eder. Başvurulan rig Mixamo spec ile ve `v1.0` ile başlayan bir model sürümüyle oluşturulduysa, retarget çağrısı bir hatayla başarısız olur. İstenen çıktı biçimi GLB veya FBX olmalıdır; hizmet başka bir dosya türü döndürürse, düğüm bir hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `retarget_görev_id` | Oluşturulan animasyonlu 3B model dosyası (yalnızca geriye dönük uyumluluk için). | STRING |
| `yeniden hedefleme task_id` | Retarget işlemini izlemek için görev kimliği. | RETARGET_TASK_ID |
| `GLB` | `out_format` ile belirlenen biçimde animasyonlu 3B model. GLB ve FBX çıkışları aynı dosyayı taşır. | FILE3DGLB |
| `FBX` | `out_format` ile belirlenen biçimde animasyonlu 3B model. GLB ve FBX çıkışları aynı dosyayı taşır. | FILE3DFBX |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoRetargetNode/tr.md)

---
**Source fingerprint (SHA-256):** `a710628f6149b0e6a951381992825b2d85ffd95779d37817ad8b0d09e9504a6b`
