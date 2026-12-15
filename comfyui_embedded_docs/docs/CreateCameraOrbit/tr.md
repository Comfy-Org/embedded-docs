# Kamera Yörüngesi Oluştur

İlk kameranın hedefi etrafında bir kamera düzeneği kurar: varsayılan olarak bir döner tabla, `pitch` ayarlandığında eğimli bir tarama ve isteğe bağlı olarak doğrudan aşağı ve yukarı bakışlar. Onu çerçeveleyen bir ön kameranın etrafında dönmek için kamera yerine bir mesh bağlayın. Render Mesh, her kamera için bir görüntü oluşturur; Bake Texture From Views ise bunları mesh üzerine geri yansıtır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `camera_info` | Yörüngenin ilk kamerası. Bir kamera listesi, içindeki her kameranın etrafında yörünge oluşturur. Bir mesh, onu çerçeveleyen bir ön kameradan başlar. | LOAD3D_CAMERA / MESH | Evet | - |
| `sayı` | Tarama boyunca eşit aralıklarla yerleştirilmiş kameralar. Varsayılan: 4. | INT | Evet | 1 ile 64 arası |
| `sapma` | Hedef etrafındaki toplam dönüş; Create Camera Info'nun yaw yönünde. Tam turlar ilk kameraya bir adım kala durur; diğer taramalar son kamerada biter. Varsayılan: 360.0. | FLOAT | Evet | -720.0 ile 720.0 arası (adım: 1.0) |
| `eğim` | Hedef üzerindeki toplam eğim; pozitif değerler Create Camera Info'nun pitch değeri gibi yükselir; 90'ı geçince kameralar üstten geçer. Tam turlar `yaw` gibi döngü yapar. Varsayılan: 0.0. | FLOAT | Evet | -720.0 ile 720.0 arası (adım: 1.0) |
| `kutuplar` | Hedefe doğrudan aşağı ve/veya yukarı bakışlar; yörüngeden sonra eklenir. Görüntülerinin üstü, giriş kamerasından uzağa bakar. Varsayılan: `"none"`. | DYNAMIC_COMBO | Evet | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Giriş kamerasından yörüngenin ilk kamerasına dönüş; Create Camera Info'nun yaw yönünde. Varsayılan: 0.0. | FLOAT | Hayır | -360.0 ile 360.0 arası (adım: 1.0) |
| `start_pitch` | Giriş kamerasından yörüngenin ilk kamerasına eğim; pozitif değerler Create Camera Info'nun pitch değeri gibi yükselir. Varsayılan: 0.0. | FLOAT | Hayır | -360.0 ile 360.0 arası (adım: 1.0) |

### tilted top and bottom Girdileri

`poles` değeri `"tilted top and bottom"` olarak ayarlandığında kullanılabilir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `tilt` | Çiftin tam aşağı ve tam yukarı yönünden eğilme derecesi: pozitif değerlerde üstteki giriş kamerasına doğru, alttaki ise ondan uzağa eğilir; negatif değerler yönleri tersine çevirir. Varsayılan: 45.0. | FLOAT | Evet | -90.0 ile 90.0 arası (adım: 1.0) |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `camera_info` | Düzeneğin kamera listesi: her giriş kamerası için önce yörünge kameraları, ardından o kameranın kutup görünümleri gelir. | LOAD3D_CAMERA |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/tr.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
