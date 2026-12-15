# Google Gemini Text to Speech

Google Gemini Text to Speech متن نوشته‌شده را با مدل‌های TTS Gemini 3.8 گوگل به صدای گفتاری تبدیل می‌کند. متن کلمه‌به‌کلمه تا 5,000 کاراکتر گفته می‌شود و تگ‌های درون‌خطی مانند `<laugh>`، `<sigh>` یا `<short pause>` به‌صورت صدا اجرا می‌شوند. نحوه بیان به‌طور جداگانه با `style` تنظیم می‌شود و صدا از یک گروه زبانی انتخاب می‌شود که صداها را بر اساس لهجه بومی فهرست می‌کند. این گره یک فایل صوتی واحد برمی‌گرداند.

## ورودی‌ها

| پارامتر | توضیحات | نوع داده | الزامی | محدوده |
|-----------|-------------|-----------|----------|-------|
| `model` | مدل تبدیل متن به گفتار Gemini. Flash-Lite سریع‌تر و ارزان‌تر است، اما ممکن است پایان متن طولانی چینی یا ژاپنی را جا بیندازد و فهرست‌های طولانی اعداد را اشتباه بخواند. (پیش‌فرض: `"gemini-3.8-flash-tts"`) | COMBO | بله | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | متنی که باید گفته شود و کلمه‌به‌کلمه خوانده می‌شود. تگ‌هایی مانند `<laugh>`، `<sigh>` یا `<short pause>` به‌صورت صدا اجرا می‌شوند، در حالی که دستوری مانند «cheerfully» با صدای بلند خوانده می‌شود؛ بنابراین دستورها را به‌جای آن در `style` قرار دهید. (پیش‌فرض: "Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time.") | STRING | بله | 1 تا 5000 کاراکتر |
| `language` | صداها را بر اساس لهجه بومی گروه‌بندی می‌کند. با انتخاب یک گروه، یک انتخاب‌گر `voice` با صداهای ضبط‌شده به آن زبان نمایش داده می‌شود. (پیش‌فرض: `"English (US)"`) | DYNAMIC_COMBO | بله | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | نحوه بیان جمله، برای مثال «warm and calm» یا «whispering». برای بیان طبیعی صدا خالی بگذارید. (پیش‌فرض: خالی) | STRING | خیر | هر متنی |
| `seed` | `seed` کنترل می‌کند که گره دوباره اجرا شود یا نه؛ نتایج بدون توجه به seed قطعی نیستند. (پیش‌فرض: 42) | INT | بله | 0 تا 2147483647 |

### ورودی‌های صدا

با انتخاب یک گروه زبانی در بالا، یک انتخاب‌گر باز می‌شود:

| پارامتر | توضیحات | نوع داده | الزامی | محدوده |
|-----------|-------------|-----------|----------|-------|
| `voice` | صدایی که برای جمله استفاده می‌شود، همراه با جنسیت و لحنی یک‌کلمه‌ای فهرست شده است، برای مثال `Kore (female, firm)`. هر صدایی می‌تواند زبان‌های دیگر را بخواند، بنابراین یک صدای English (US) که چینی صحبت می‌کند لهجه‌اش را حفظ می‌کند. (پیش‌فرض: `"Kore (female, firm)"` برای English (US)) | COMBO | بله | همه صداهای گروه انتخاب‌شده |

**توجه:** هر گروه زبانی صداهای خودش را فهرست می‌کند، از 2 صدا برای Amharic تا بیش از 300 صدا برای English (US)؛ انتخاب‌گر گروهی را که انتخاب کرده‌اید نشان می‌دهد و مجموعه کامل 2,150 صدا است. ورودی `text` نباید خالی باشد و متن طولانی‌تر از 5,000 کاراکتر رد می‌شود.

**توجه:** تگ‌های داخل `text` به‌صورت صدا اجرا می‌شوند، اما هر چیز دیگری گفته می‌شود، از جمله واژه‌هایی که شبیه دستور به نظر می‌رسند. واژه‌های مربوط به سبک باید در `style` قرار بگیرند؛ این مقدار به‌عنوان دستور بیان به مدل داده می‌شود و پیش از ارسال حذف می‌گردد.

## خروجی‌ها

| نام خروجی | توضیحات | نوع داده |
|-------------|-------------|-----------|
| `audio` | گفتار تولیدشده به‌صورت یک فایل صوتی. | AUDIO |

> این مستند با هوش مصنوعی تهیه شده است. اگر خطایی دیدید یا پیشنهادی برای بهبود دارید، خوشحال می‌شویم مشارکت کنید! [ویرایش در GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/fa.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
