# Kamera Yörüngesi Oluştur

İlk kameranın hedefi etrafında bir kamera düzeneği oluşturur: varsayılan olarak bir döner tabla, `pitch` ayarlandığında eğimli bir tarama ve isteğe bağlı olarak doğrudan aşağı ve yukarı görünümler. Bir kamera yerine bir mesh bağlayarak, onu çerçeveleyen bir ön kameranın etrafında yörünge oluşturabilirsiniz. Render Mesh her kamera için bir görüntü oluşturur ve Bake Texture From Views bunları mesh üzerine geri yansıtır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `camera_info` | Yörüngenin ilk kamerası. Bir kamera listesi, içindeki her kamera için yörünge oluşturur. Bir mesh ise onu çerçeveleyen bir ön kameradan başlar. | LOAD3D_CAMERA / MESH | Evet | - |
| `sayı` | Tarama boyunca eşit aralıklarla yerleştirilmiş kameralar. Varsayılan: 4. | INT | Evet | 1 ile 64 arası |
| `sapma` | Create Camera Info'nun yaw yönünde, hedef etrafındaki toplam dönüş. Tam turlar ilk kameradan bir adım önce durur; diğer taramalar son kamerada biter. Varsayılan: 360.0. | FLOAT | Evet | -720.0 ile 720.0 arası (adım 1.0) |
| `eğim` | Hedef üzerindeki toplam eğim; Create Camera Info'nun pitch değeri gibi pozitif değerler yükselir; 90'ı geçince kameralar üstten geçer. Tam turlar `yaw` gibi döngü yapar. Varsayılan: 0.0. | FLOAT | Evet | -720.0 ile 720.0 arası (adım 1.0) |
| `kutuplar` | Hedefe doğrudan aşağı ve/veya yukarı bakan görünümler; yörüngeden sonra eklenir. Görüntülerinin üst tarafı giriş kamerasından uzağa bakar. Varsayılan: `"none"`. | DYNAMIC_COMBO | Evet | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Giriş kamerasından yörüngenin ilk kamerasına dönüş; Create Camera Info'nun yaw yönünde. Varsayılan: 0.0. | FLOAT | Hayır | -360.0 ile 360.0 arası (adım 1.0) |
| `start_pitch` | Giriş kamerasından yörüngenin ilk kamerasına eğim; Create Camera Info'nun pitch değeri gibi pozitif değerler yükselir. Varsayılan: 0.0. | FLOAT | Hayır | -360.0 ile 360.0 arası (adım 1.0) |

### tilted top and bottom Girdileri

`poles` değeri `"tilted top and bottom"` olarak ayarlandığında kullanılabilir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `tilt` | Çiftin tam aşağı ve tam yukarı yönünden eğildiği açı (derece): üstteki giriş kamerasına doğru, alttaki ise ondan uzağa. Varsayılan: 45.0. | FLOAT | Evet | -90.0 ile 90.0 arası (adım 1.0) |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `camera_info` | Düzeneğin kamera listesi; önce yörünge sırası, ardından kutup görünümleri. | LOAD3D_CAMERA |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/tr.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
