# שנה גודל תמונה/מסכה

צומת Resize Image/Mask מספק מספר שיטות לשינוי הממדים של תמונת קלט או מסכה. ניתן להגדיל לפי מכפיל, לקבוע ממדים ספציפיים, להתאים לגודל של קלט אחר, או להתאים לפי מספר פיקסלים, תוך שימוש בשיטות אינטרפולציה שונות לשם איכות.

## קלטים

| פרמטר | תיאור | סוג נתון | נדרש | טווח |
| --- | --- | --- | --- | --- |
| `input` | התמונה או המסכה שיש לשנות את גודלן. | IMAGE או MASK | כן | לא רלוונטי |
| `resize_type` | השיטה שבה נקבע הגודל החדש. הפרמטרים הנדרשים משתנים בהתאם לסוג שנבחר. | COMBO | כן | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | מקדם ההגדלה. נדרש כאשר `resize_type` הוא `SCALE_BY` (ברירת מחדל: 1.00). | FLOAT | לא | 0.01 עד 8.0 |
| `width` | רוחב היעד בפיקסלים. נדרש כאשר `resize_type` הוא `SCALE_DIMENSIONS` או `SCALE_WIDTH` (ברירת מחדל: 512). | INT | לא | 0 עד 8192 |
| `height` | גובה היעד בפיקסלים. נדרש כאשר `resize_type` הוא `SCALE_DIMENSIONS` או `SCALE_HEIGHT` (ברירת מחדל: 512). | INT | לא | 0 עד 8192 |
| `crop` | שיטת החיתוך להחלה כאשר הממדים אינם תואמים ליחס הגובה-רוחב. זמין רק כאשר `resize_type` הוא `SCALE_DIMENSIONS` או `MATCH_SIZE` (ברירת מחדל: "center"). | COMBO | לא | `"disabled"`<br>`"center"` |
| `longer_size` | גודל היעד עבור הצד הארוך של התמונה. נדרש כאשר `resize_type` הוא `SCALE_LONGER_DIMENSION` (ברירת מחדל: 512). | INT | לא | 0 עד 8192 |
| `shorter_size` | גודל היעד עבור הצד הקצר של התמונה. נדרש כאשר `resize_type` הוא `SCALE_SHORTER_DIMENSION` (ברירת מחדל: 512). | INT | לא | 0 עד 8192 |
| `megapixels` | מספר המגה-פיקסלים הכולל ביעד. נדרש כאשר `resize_type` הוא `SCALE_TOTAL_PIXELS` (ברירת מחדל: 1.0). | FLOAT | לא | 0.01 עד 16.0 |
| `match` | תמונה או מסכה שאליהן יותאם גודל הקלט. נדרש כאשר `resize_type` הוא `MATCH_SIZE`. | IMAGE או MASK | לא | לא רלוונטי |
| `multiple` | המספר שהרוחב והגובה הופכים למתחלקים בו; שימושי ליישור latent (למשל 8 או 64). נדרש כאשר `resize_type` הוא `SCALE_TO_MULTIPLE` או `STRETCH_TO_MULTIPLE` (ברירת מחדל: 8). `SCALE_TO_MULTIPLE` מגדיל עד לכיסוי גודל היעד, חותך מהמרכז חזרה אל גודל היעד תוך שמירה על יחס הגובה-רוחב; `STRETCH_TO_MULTIPLE` משנה את הגודל לכפולה הקטנה הקרובה ביותר ללא חיתוך. | INT | לא | 1 עד 8192 |
| `scale_method` | אלגוריתם האינטרפולציה המשמש לשינוי גודל (ברירת מחדל: "area"). | COMBO | כן | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**הערה:** הפרמטר `crop` זמין ורלוונטי רק כאשר `resize_type` מוגדר ל-`SCALE_DIMENSIONS` או `MATCH_SIZE`. בעת שימוש ב-`SCALE_WIDTH` או `SCALE_HEIGHT`, הממד האחר מותאם אוטומטית כדי לשמור על יחס הגובה-רוחב המקורי.

## פלטים

| שם פלט | תיאור | סוג נתון |
| --- | --- | --- |
| `resized` | התמונה או המסכה לאחר שינוי הגודל, בהתאמה לסוג הנתון של הקלט. | IMAGE או MASK |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/he.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
