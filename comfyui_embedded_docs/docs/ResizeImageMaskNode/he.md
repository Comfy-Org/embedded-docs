# שנה גודל תמונה/מסכה

צומת Resize Image/Mask מספק מספר שיטות לשינוי הממדים של תמונת קלט או מסכת קלט. ניתן לשנות קנה מידה לפי מכפיל, לקבוע מידות ספציפיות, להתאים לגודל של קלט אחר, או לכוונן לפי מספר פיקסלים, תוך שימוש בשיטות אינטרפולציה שונות לצורך איכות.

## קלטים

| פרמטר | תיאור | סוג נתונים | חובה | טווח |
| --- | --- | --- | --- | --- |
| `input` | התמונה או המסכה שיש לשנות את גודלן. | IMAGE או MASK | כן | לא רלוונטי |
| `resize_type` | השיטה לקביעת הגודל החדש. הפרמטרים הנדרשים משתנים בהתאם לסוג שנבחר. | COMBO | כן | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | מקדם שינוי קנה המידה. נדרש כאשר `resize_type` הוא `SCALE_BY` (ברירת מחדל: 1.00). | FLOAT | לא | 0.01 עד 8.0 |
| `width` | הרוחב הרצוי בפיקסלים. נדרש כאשר `resize_type` הוא `SCALE_DIMENSIONS` או `SCALE_WIDTH` (ברירת מחדל: 512). | INT | לא | 0 עד 16384 |
| `height` | הגובה הרצוי בפיקסלים. נדרש כאשר `resize_type` הוא `SCALE_DIMENSIONS` או `SCALE_HEIGHT` (ברירת מחדל: 512). | INT | לא | 0 עד 16384 |
| `crop` | שיטת החיתוך להחלה כאשר המידות אינן תואמות את יחס הגובה-רוחב. זמין רק כאשר `resize_type` הוא `SCALE_DIMENSIONS` או `MATCH_SIZE` (ברירת מחדל: "center"). | COMBO | לא | `"disabled"`<br>`"center"` |
| `longer_size` | הגודל הרצוי עבור הצד הארוך של התמונה. נדרש כאשר `resize_type` הוא `SCALE_LONGER_DIMENSION` (ברירת מחדל: 512). | INT | לא | 0 עד 16384 |
| `shorter_size` | הגודל הרצוי עבור הצד הקצר של התמונה. נדרש כאשר `resize_type` הוא `SCALE_SHORTER_DIMENSION` (ברירת מחדל: 512). | INT | לא | 0 עד 16384 |
| `megapixels` | המספר הכולל הרצוי של מגה-פיקסלים. נדרש כאשר `resize_type` הוא `SCALE_TOTAL_PIXELS` (ברירת מחדל: 1.0). | FLOAT | לא | 0.01 עד 16.0 |
| `match` | תמונה או מסכה שאליהן יותאם גודל הקלט. נדרש כאשר `resize_type` הוא `MATCH_SIZE`. | IMAGE או MASK | לא | לא רלוונטי |
| `multiple` | המספר שאליו הרוחב והגובה יותאמו כך שיתחלקו בו; שימושי ליישור ל-latent (למשל 8 או 64). נדרש כאשר `resize_type` הוא `SCALE_TO_MULTIPLE` או `STRETCH_TO_MULTIPLE` (ברירת מחדל: 8). `SCALE_TO_MULTIPLE` משנה את הגודל לגודל המעוגל כלפי מטה לכפולה הקרובה, שלעולם אינו גדול מהקלט, ומבצע חיתוך מרכזי בהתאם; הוא מחזיר את הקלט ללא שינוי כאשר ממד כלשהו קטן מ-`multiple`. `STRETCH_TO_MULTIPLE` משנה את הגודל של כל ממד כלפי מטה לכפולה הקרובה ללא חיתוך, אך לעולם לא מתחת ל-`multiple`. מידה קטנה מ-`multiple` מוגדלת ל-`multiple`. | INT | לא | 1 עד 16384 |
| `scale_method` | אלגוריתם האינטרפולציה המשמש לשינוי קנה המידה (ברירת מחדל: "area"). | COMBO | כן | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"`<br>`"ravu"` |

**הערה:** הפרמטר `crop` זמין ורלוונטי רק כאשר `resize_type` מוגדר ל-`SCALE_DIMENSIONS` או `MATCH_SIZE`. כאשר משתמשים ב-`SCALE_WIDTH` או `SCALE_HEIGHT`, הממד האחר משתנה אוטומטית כדי לשמור על יחס הגובה-רוחב המקורי.

## פלטים

| שם פלט | תיאור | סוג נתונים |
| --- | --- | --- |
| `resized` | התמונה או המסכה ששונו בגודלן, בהתאמה לסוג הנתונים של הקלט. | IMAGE או MASK |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/he.md)

---
**Source fingerprint (SHA-256):** `6155e5d5d98a2c7b14099bb42f4234f8da1a0fe714a10c16096546fbf6ad0a8c`
