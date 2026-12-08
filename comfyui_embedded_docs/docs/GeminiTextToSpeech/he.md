# Google Gemini Text to Speech

Google Gemini Text to Speech הופך טקסט כתוב לשמע מדובר באמצעות מודלי Gemini 3.8 TTS של Google. הטקסט נקרא מילה במילה, עד 5,000 תווים, ותגים מוטבעים כגון `<laugh>`, `<sigh>` או `<short pause>` מבוצעים כצלילים. אופן ההגשה מוגדר בנפרד באמצעות `style`, והקול נבחר מתוך קבוצת שפה שמפרטת את הקולות לפי מבטא ילידי. הצומת מחזיר קובץ שמע בודד.

## קלטים

| פרמטר | תיאור | סוג נתון | חובה | טווח |
|-----------|-------------|-----------|----------|-------|
| `model` | מודל ה-text-to-speech של Gemini. Flash-Lite מהיר וזול יותר, אך הוא עלול לדלג על סוף טקסט סיני או יפני ארוך ולקרוא באופן שגוי רשימות ארוכות של מספרים. (ברירת מחדל: `"gemini-3.8-flash-tts"`) | COMBO | כן | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | הטקסט שיש להשמיע, נקרא מילה במילה. תגים כגון `<laugh>`, `<sigh>` או `<short pause>` מבוצעים כצלילים, ואילו הוראה כמו "cheerfully" נקראת בקול, לכן יש לשים הוראות ב-`style` במקום. (ברירת מחדל: "Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time.") | STRING | כן | 1 עד 5000 תווים |
| `language` | מקבץ את הקולות לפי מבטא ילידי. בחירת קבוצה חושפת בורר `voice` עם הקולות שהוקלטו בשפה זו. (ברירת מחדל: `"English (US)"`) | DYNAMIC_COMBO | כן | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | כיצד יש להגיש את השורה, למשל "warm and calm" או "whispering". השאר ריק עבור ההגשה הטבעית של הקול. (ברירת מחדל: ריק) | STRING | לא | טקסט כלשהו |
| `seed` | `seed` קובע אם הצומת יופעל מחדש; התוצאות אינן דטרמיניסטיות ללא תלות ב-`seed`. (ברירת מחדל: 42) | INT | כן | 0 עד 2147483647 |

### קלטי קול

בחירת קבוצת שפה למעלה פותחת בורר אחד:

| פרמטר | תיאור | סוג נתון | חובה | טווח |
|-----------|-------------|-----------|----------|-------|
| `voice` | הקול המשמש לשורה, מופיע עם המגדר וטון של מילה אחת, למשל `Kore (female, firm)`. כל קול יכול לקרוא שפות אחרות, כך שקול של אנגלית (ארה"ב) המדבר סינית שומר על המבטא שלו. (ברירת מחדל: `"Kore (female, firm)"` עבור אנגלית (ארה"ב)) | COMBO | כן | כל קול בקבוצה שנבחרה |

**הערה:** כל קבוצת שפה מפרטת את הקולות שלה, מ-2 עבור אמהרית ועד למעלה מ-300 עבור אנגלית (ארה"ב); הבורר מציג את הקבוצה שבחרת, והמערך המלא הוא 2,150 קולות. הקלט `text` חייב שלא להיות ריק, וטקסט ארוך מ-5,000 תווים נדחה.

**הערה:** תגים בתוך `text` מבוצעים כצלילים, אך כל השאר נקרא בקול, כולל מילים שנראות כמו הוראה. מילות סגנון שייכות ל-`style`, שמועבר למודל כהוראת הגשה ומוסר לפני השליחה.

## פלטים

| שם פלט | תיאור | סוג נתון |
|-------------|-------------|-----------|
| `audio` | הדיבור שנוצר כקובץ שמע. | AUDIO |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/he.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
