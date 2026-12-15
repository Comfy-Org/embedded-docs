# ByteDance Seed Audio 1.5 Stem Separation

ByteDance Seed Audio 1.5 ile sesi bir vokal parçasına, bir ses efektleri parçasına ve bir müzik parçasına ayırın. En iyi diyaloglar, filmler ve videolar üzerinde çalışır; şarkılar genellikle ByteDance'in içerik filtresi tarafından reddedilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `audio` | Ayrıştırılacak ses, 2 saniye ile 6 dakika arası. Çok kanallı bir girdinin yalnızca ilk kanalı kullanılır. | AUDIO | Evet | 2 saniye ile 6 dakika arası |
| `seed` | `seed`, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar tohum değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar:**

* Sesin uzunluğu 2 saniye ile 6 dakika arasında olmalıdır.
* Çok kanallı ses, yüklenmeden önce ilk kanalına indirgenir; diğer kanallar yok sayılır.
* Hizmet üçten az parça döndürdüğünde düğüm hatayla durur; bu, içerik filtresinin girdiyi reddettiği durumlarda, örneğin birçok şarkıda meydana gelir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `vocals` | Yalıtılmış vokal (konuşma veya şarkı söyleme) parçası. | AUDIO |
| `effects` | Yalıtılmış ses efektleri parçası. | AUDIO |
| `music` | Yalıtılmış arka plan müziği parçası. | AUDIO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/tr.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
