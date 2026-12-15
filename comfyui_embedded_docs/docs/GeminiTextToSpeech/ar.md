# Google Gemini Text to Speech

Google Gemini Text to Speech يحوّل النص المكتوب إلى صوت منطوق باستخدام نماذج Gemini 3.8 TTS من Google. يُلفظ النص كلمة بكلمة، حتى 5000 حرف، وتُؤدَّى الوسوم المضمّنة مثل `<laugh>` أو `<sigh>` أو `<short pause>` كأصوات. ويُضبط أسلوب الأداء بشكل منفصل باستخدام `style`، ويُختار الصوت من مجموعة لغوية تسرد الأصوات حسب اللكنة الأصلية. تُرجع العقدة ملفًا صوتيًا واحدًا.

## المدخلات

| المعامل | الوصف | نوع البيانات | مطلوب | النطاق |
|-----------|-------------|-----------|----------|-------|
| `model` | نموذج تحويل النص إلى كلام من Gemini. يكون Flash-Lite أسرع وأقل تكلفة، لكنه قد يتخطى نهاية النصوص الطويلة بالصينية أو اليابانية ويخطئ في قراءة قوائم الأرقام الطويلة. (افتراضي: `"gemini-3.8-flash-tts"`) | COMBO | نعم | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | النص المراد نطقه، ويُقرأ كلمة بكلمة. تُؤدَّى الوسوم مثل `<laugh>` أو `<sigh>` أو `<short pause>` كأصوات، بينما يُلفظ التوجيه مثل "cheerfully" بصوت عالٍ، لذا ضع التوجيهات في `style` بدلًا من ذلك. (افتراضي: "Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time.") | STRING | نعم | 1 إلى 5000 حرف |
| `language` | يجمع الأصوات حسب اللكنة الأصلية. يؤدي اختيار مجموعة إلى إظهار محدِّد `voice` يتضمن الأصوات المسجلة بتلك اللغة. (افتراضي: `"English (US)"`) | DYNAMIC_COMBO | نعم | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | كيفية أداء الجملة، على سبيل المثال "warm and calm" أو "whispering". اتركه فارغًا للأداء الطبيعي للصوت. (افتراضي: فارغ) | STRING | لا | أي نص |
| `seed` | يتحكم `seed` فيما إذا كان ينبغي إعادة تشغيل العقدة؛ النتائج غير حتمية بغض النظر عن `seed`. (افتراضي: 42) | INT | نعم | 0 إلى 2147483647 |

### مدخلات الصوت

يؤدي اختيار مجموعة لغوية أعلاه إلى فتح محدِّد واحد:

| المعامل | الوصف | نوع البيانات | مطلوب | النطاق |
|-----------|-------------|-----------|----------|-------|
| `voice` | الصوت المستخدم للجملة، مذكور مع جنسه ونبرة من كلمة واحدة، على سبيل المثال `Kore (female, firm)`. يمكن لأي صوت قراءة لغات أخرى، لذا يحتفظ صوت English (US) بلكنته عند قراءة الصينية. (افتراضي: `"Kore (female, firm)"` لـ English (US)) | COMBO | نعم | كل صوت في المجموعة المحددة |

**ملاحظة:** تسرد كل مجموعة لغوية أصواتها الخاصة، من صوتين للأمهرية إلى أكثر من 300 لـ English (US)؛ يعرض المنتقي المجموعة التي اخترتها، والمجموعة الكاملة تضم 2,150 صوتًا. يجب ألا يكون الإدخال `text` فارغًا، ويُرفض النص الأطول من 5000 حرف.

**ملاحظة:** تُؤدَّى الوسوم داخل `text` كأصوات، بينما يُلفظ كل شيء آخر، بما في ذلك الكلمات التي تبدو كتوجيه. تنتمي كلمات الأسلوب إلى `style`، الذي يُمرَّر إلى النموذج كتعليمات للأداء ويُزال قبل الإرسال.

## المخرجات

| اسم المخرج | الوصف | نوع البيانات |
|-------------|-------------|-----------|
| `audio` | الكلام المُنشأ كملف صوتي. | AUDIO |

> تم إنشاء هذه الوثيقة بواسطة الذكاء الاصطناعي. إذا وجدت أي أخطاء أو لديك اقتراحات للتحسين، فلا تتردد في المساهمة! [تحرير على GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/ar.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
