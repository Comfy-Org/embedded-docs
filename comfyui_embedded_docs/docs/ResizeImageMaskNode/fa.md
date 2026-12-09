# تغییر اندازه تصویر/ماسک

گره Resize Image/Mask چندین روش برای تغییر ابعاد تصویر یا ماسک ورودی فراهم می‌کند. این گره می‌تواند با یک ضریب مقیاس‌دهی کند، ابعاد مشخصی تعیین کند، اندازه یک ورودی دیگر را تطبیق دهد یا بر اساس تعداد پیکسل تنظیم کند و برای کیفیت از روش‌های مختلف درون‌یابی استفاده نماید.

## ورودی‌ها

| پارامتر | توضیحات | نوع داده | الزامی | بازه |
| --- | --- | --- | --- | --- |
| `ورودی` | تصویر یا ماسکی که باید تغییر اندازه داده شود. | IMAGE or MASK | بله | N/A |
| `نوع تغییر اندازه` | روشی که برای تعیین اندازه جدید استفاده می‌شود. پارامترهای لازم بسته به نوع انتخاب‌شده تغییر می‌کنند. | COMBO | بله | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | ضریب مقیاس‌دهی. زمانی لازم است که `resize_type` برابر `SCALE_BY` باشد (پیش‌فرض: 1.00). | FLOAT | خیر | 0.01 تا 8.0 |
| `width` | عرض هدف بر حسب پیکسل. زمانی لازم است که `resize_type` برابر `SCALE_DIMENSIONS` یا `SCALE_WIDTH` باشد (پیش‌فرض: 512). | INT | خیر | 0 تا 8192 |
| `height` | ارتفاع هدف بر حسب پیکسل. زمانی لازم است که `resize_type` برابر `SCALE_DIMENSIONS` یا `SCALE_HEIGHT` باشد (پیش‌فرض: 512). | INT | خیر | 0 تا 8192 |
| `crop` | روش برشی که هنگام عدم تطابق ابعاد با نسبت تصویر اعمال می‌شود. فقط زمانی در دسترس است که `resize_type` برابر `SCALE_DIMENSIONS` یا `MATCH_SIZE` باشد (پیش‌فرض: "center"). | COMBO | خیر | `"disabled"`<br>`"center"` |
| `longer_size` | اندازه هدف برای ضلع بلندتر تصویر. زمانی لازم است که `resize_type` برابر `SCALE_LONGER_DIMENSION` باشد (پیش‌فرض: 512). | INT | خیر | 0 تا 8192 |
| `shorter_size` | اندازه هدف برای ضلع کوتاه‌تر تصویر. زمانی لازم است که `resize_type` برابر `SCALE_SHORTER_DIMENSION` باشد (پیش‌فرض: 512). | INT | خیر | 0 تا 8192 |
| `megapixels` | تعداد کل مگاپیکسل هدف. زمانی لازم است که `resize_type` برابر `SCALE_TOTAL_PIXELS` باشد (پیش‌فرض: 1.0). | FLOAT | خیر | 0.01 تا 16.0 |
| `match` | تصویر یا ماسکی که ورودی برای تطبیق با ابعاد آن تغییر اندازه داده می‌شود. زمانی لازم است که `resize_type` برابر `MATCH_SIZE` باشد. | IMAGE or MASK | خیر | N/A |
| `multiple` | عددی که عرض و ارتفاع بر آن بخش‌پذیر می‌شوند؛ برای هم‌ترازی نهفته مفید است (مثلاً 8 یا 64). زمانی لازم است که `resize_type` برابر `SCALE_TO_MULTIPLE` یا `STRETCH_TO_MULTIPLE` باشد (پیش‌فرض: 8). `SCALE_TO_MULTIPLE` بزرگ‌نمایی می‌کند تا اندازه هدف را بپوشاند و سپس با برش مرکزی به آن بازمی‌گردد و نسبت تصویر را حفظ می‌کند؛ `STRETCH_TO_MULTIPLE` بدون برش به نزدیک‌ترین مضرب کوچک‌تر تغییر اندازه می‌دهد. | INT | خیر | 1 تا 8192 |
| `روش مقیاس‌دهی` | الگوریتم درون‌یابی مورد استفاده برای مقیاس‌دهی (پیش‌فرض: "area"). | COMBO | بله | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**توجه:** پارامتر `crop` فقط زمانی در دسترس و مرتبط است که `resize_type` روی `SCALE_DIMENSIONS` یا `MATCH_SIZE` تنظیم شده باشد. هنگام استفاده از `SCALE_WIDTH` یا `SCALE_HEIGHT`، بُعد دیگر به‌طور خودکار برای حفظ نسبت تصویر اصلی مقیاس می‌شود.

## خروجی‌ها

| نام خروجی | توضیحات | نوع داده |
| --- | --- | --- |
| `resized` | تصویر یا ماسک تغییر اندازه داده شده، هم‌نوع با نوع داده ورودی. | IMAGE or MASK |

> این مستند با هوش مصنوعی تهیه شده است. اگر خطایی دیدید یا پیشنهادی برای بهبود دارید، خوشحال می‌شویم مشارکت کنید! [ویرایش در GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/fa.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
