# تغيير حجم الصورة/القناع

توفّر عقدة Resize Image/Mask عدة طرق لتغيير أبعاد صورة أو قناع مُدخل. يمكنها التحجيم باستخدام معامل ضرب، أو تعيين أبعاد محددة، أو مطابقة حجم مدخل آخر، أو الضبط استنادًا إلى عدد البكسلات، وذلك باستخدام طرق استيفاء متنوعة لضمان الجودة.

## المدخلات

| المعامل | الوصف | نوع البيانات | مطلوب | النطاق |
| --- | --- | --- | --- | --- |
| `الإدخال` | الصورة أو القناع المراد تغيير حجمه. | IMAGE أو MASK | نعم | غير متاح |
| `نوع تغيير الحجم` | الطريقة المستخدمة لتحديد الحجم الجديد. تتغيّر المعاملات المطلوبة بناءً على النوع المحدد. | COMBO | نعم | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | معامل التحجيم. مطلوب عندما يكون `resize_type` هو `SCALE_BY` (افتراضي: 1.00). | FLOAT | لا | 0.01 إلى 8.0 |
| `width` | العرض المستهدف بالبكسل. مطلوب عندما يكون `resize_type` هو `SCALE_DIMENSIONS` أو `SCALE_WIDTH` (افتراضي: 512). | INT | لا | 0 إلى 8192 |
| `height` | الارتفاع المستهدف بالبكسل. مطلوب عندما يكون `resize_type` هو `SCALE_DIMENSIONS` أو `SCALE_HEIGHT` (افتراضي: 512). | INT | لا | 0 إلى 8192 |
| `crop` | طريقة الاقتصاص المطبقة عندما لا تتطابق الأبعاد مع نسبة العرض إلى الارتفاع. متاحة فقط عندما يكون `resize_type` هو `SCALE_DIMENSIONS` أو `MATCH_SIZE` (افتراضي: "center"). | COMBO | لا | `"disabled"`<br>`"center"` |
| `longer_size` | الحجم المستهدف للضلع الأطول من الصورة. مطلوب عندما يكون `resize_type` هو `SCALE_LONGER_DIMENSION` (افتراضي: 512). | INT | لا | 0 إلى 8192 |
| `shorter_size` | الحجم المستهدف للضلع الأقصر من الصورة. مطلوب عندما يكون `resize_type` هو `SCALE_SHORTER_DIMENSION` (افتراضي: 512). | INT | لا | 0 إلى 8192 |
| `megapixels` | إجمالي عدد الميغابكسل المستهدف. مطلوب عندما يكون `resize_type` هو `SCALE_TOTAL_PIXELS` (افتراضي: 1.0). | FLOAT | لا | 0.01 إلى 16.0 |
| `match` | صورة أو قناع يتم تغيير حجم المدخل لمطابقة أبعاده. مطلوب عندما يكون `resize_type` هو `MATCH_SIZE`. | IMAGE أو MASK | لا | غير متاح |
| `multiple` | العدد الذي تُجعل العرض والارتفاع قابلين للقسمة عليه؛ مفيد لمحاذاة latent (مثل 8 أو 64). مطلوب عندما يكون `resize_type` هو `SCALE_TO_MULTIPLE` أو `STRETCH_TO_MULTIPLE` (افتراضي: 8). يعمل `SCALE_TO_MULTIPLE` على التحجيم لأعلى لتغطية الحجم المستهدف ثم الاقتصاص المركزي للعودة إليه مع الحفاظ على نسبة العرض إلى الارتفاع؛ أما `STRETCH_TO_MULTIPLE` فيغيّر الحجم إلى أقرب مضاعف أصغر دون اقتصاص. | INT | لا | 1 إلى 8192 |
| `طريقة التحجيم` | خوارزمية الاستيفاء المستخدمة في التحجيم (افتراضي: "area"). | COMBO | نعم | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**ملاحظة:** يكون المعامل `crop` متاحًا وذا صلة فقط عندما يتم تعيين `resize_type` إلى `SCALE_DIMENSIONS` أو `MATCH_SIZE`. عند استخدام `SCALE_WIDTH` أو `SCALE_HEIGHT`، يتم تحجيم البعد الآخر تلقائيًا للحفاظ على نسبة العرض إلى الارتفاع الأصلية.

## المخرجات

| اسم المخرج | الوصف | نوع البيانات |
| --- | --- | --- |
| `resized` | الصورة أو القناع بعد تغيير الحجم، بما يطابق نوع بيانات المدخل. | IMAGE أو MASK |

> تم إنشاء هذه الوثيقة بواسطة الذكاء الاصطناعي. إذا وجدت أي أخطاء أو لديك اقتراحات للتحسين، فلا تتردد في المساهمة! [تحرير على GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/ar.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
