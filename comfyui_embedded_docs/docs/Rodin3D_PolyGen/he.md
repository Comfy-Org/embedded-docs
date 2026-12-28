# Rodin 3D חכם בעל מספר פוליגונים נמוך

הצומת Rodin 3D Smart Low-Poly יוצר מודל low-poly נקי מתמונות, מפרומפט טקסט, ממשימת Rodin או ממודל 3D קיים, באמצעות ה-API של Rodin. אתה בוחר את מספר הפאות ואת מצב הרשת, והתוצאה יכולה לקבל טקסטורה באותה קריאה.

## קלטים

### קלטים משותפים

| פרמטר | תיאור | סוג נתונים | נדרש | טווח |
|-----------|-------------|-----------|----------|-------|
| `מקור` | ממה לבנות את מודל ה-low-poly. | DYNAMIC_COMBO | כן | `"images"`<br>`"text"`<br>`"Rodin task"`<br>`"3D model"` |
| `זרע` | לא נשלח ל-Rodin. שנה אותו כדי להריץ שוב עם אותם הקלטים (ברירת מחדל: 42). | INT | כן | 0 עד 2147483647 |

כל אפשרות מקור מציגה את קלטי המקור שלה בתוספת הגדרות ה-low-poly לאותו מקור, המפורטות להלן.

### קלטים של images

| פרמטר | תיאור | סוג נתונים | נדרש | טווח |
|-----------|-------------|-----------|----------|-------|
| `images` | 1 עד 5 תצוגות של אותו אובייקט. חריץ מתרחב: חבר תמונות ל-`image_1` עד `image_5`. | AUTOGROW | כן | 1 עד 5 תמונות |
| `face_count` | מספר משוער של משולשים; מרובע נספר כשניים. NGon בדרך כלל מחזיר פחות (ברירת מחדל: 4000). | INT | כן | 200 עד 10000 |
| `mesh_mode` | קבצי glb ו-stl תמיד שומרים משולשים; השתמש ב-fbx או obj כדי לשמור מרובעים ו-n-גונים (ברירת מחדל: `"Quad"`). | COMBO | כן | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ו-stl מגיעים ללא טקסטורות (ברירת מחדל: `"glb"`). | COMBO | כן | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None מחזיר את הגיאומטריה בלבד ומתעלם מהגדרות הטקסטורה (ברירת מחדל: `"PBR"`). | COMBO | כן | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | רמת פירוט הטקסטורה (ברירת מחדל: `"medium"`). | COMBO | כן | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | גודל הטקסטורה: 2K עבור Basic ו-4K עבור High, או 6K ו-12K עם texture_mode extreme-high (ברירת מחדל: `"Basic"`). | COMBO | כן | `"Basic"`<br>`"High"` |
| `uhd_texture` | חדד פרטי טקסטורה עדינים והכפל את גודל טקסטורת צבע הבסיס, למעט עם texture_mode extreme-high. השאר אותו כבוי אם התוצאה מציגה פגמים (ברירת מחדל: False). | BOOLEAN | כן | False<br>True |

### קלטים של text

| פרמטר | תיאור | סוג נתונים | נדרש | טווח |
|-----------|-------------|-----------|----------|-------|
| `prompt` | תיאור טקסטואלי של המודל (ברירת מחדל: ריק). | STRING | כן | 1 עד 1024 תווים |
| `face_count` | מספר משוער של משולשים; מרובע נספר כשניים. NGon בדרך כלל מחזיר פחות (ברירת מחדל: 4000). | INT | כן | 200 עד 10000 |
| `mesh_mode` | קבצי glb ו-stl תמיד שומרים משולשים; השתמש ב-fbx או obj כדי לשמור מרובעים ו-n-גונים (ברירת מחדל: `"Quad"`). | COMBO | כן | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ו-stl מגיעים ללא טקסטורות (ברירת מחדל: `"glb"`). | COMBO | כן | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None מחזיר את הגיאומטריה בלבד ומתעלם מהגדרות הטקסטורה (ברירת מחדל: `"PBR"`). | COMBO | כן | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | רמת פירוט הטקסטורה (ברירת מחדל: `"medium"`). | COMBO | כן | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | גודל הטקסטורה: 2K עבור Basic ו-4K עבור High, או 6K ו-12K עם texture_mode extreme-high (ברירת מחדל: `"Basic"`). | COMBO | כן | `"Basic"`<br>`"High"` |
| `uhd_texture` | חדד פרטי טקסטורה עדינים והכפל את גודל טקסטורת צבע הבסיס, למעט עם texture_mode extreme-high. השאר אותו כבוי אם התוצאה מציגה פגמים (ברירת מחדל: False). | BOOLEAN | כן | False<br>True |

### קלטים של Rodin task

| פרמטר | תיאור | סוג נתונים | נדרש | טווח |
|-----------|-------------|-----------|----------|-------|
| `rodin_task_id` | מזהה משימה מצומת Rodin Gen-2.5. הטקסטורות נוצרות מחדש מהתמונות או מהפרומפט של אותה משימה. | RODIN_TASK_ID, STRING | כן | N/A |
| `face_count` | מספר משוער של משולשים; מרובע נספר כשניים. NGon בדרך כלל מחזיר פחות (ברירת מחדל: 4000). | INT | כן | 200 עד 10000 |
| `mesh_mode` | קבצי glb ו-stl תמיד שומרים משולשים; השתמש ב-fbx או obj כדי לשמור מרובעים ו-n-גונים (ברירת מחדל: `"Quad"`). | COMBO | כן | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ו-stl מגיעים ללא טקסטורות (ברירת מחדל: `"glb"`). | COMBO | כן | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None מחזיר את הגיאומטריה בלבד ומתעלם מהגדרות הטקסטורה (ברירת מחדל: `"PBR"`). | COMBO | כן | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | רמת פירוט הטקסטורה (ברירת מחדל: `"medium"`). | COMBO | כן | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | גודל הטקסטורה: 2K עבור Basic ו-4K עבור High, או 6K ו-12K עם texture_mode extreme-high (ברירת מחדל: `"Basic"`). | COMBO | כן | `"Basic"`<br>`"High"` |
| `uhd_texture` | חדד פרטי טקסטורה עדינים והכפל את גודל טקסטורת צבע הבסיס, למעט עם texture_mode extreme-high. השאר אותו כבוי אם התוצאה מציגה פגמים (ברירת מחדל: False). | BOOLEAN | כן | False<br>True |

### קלטים של 3D model

| פרמטר | תיאור | סוג נתונים | נדרש | טווח |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | קובץ GLB, FBX, OBJ, STL או USDZ, עם +Y כלפי מעלה, או +Z כלפי מעלה עבור STL. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | כן | N/A |
| `face_count` | מספר משוער של משולשים; מרובע נספר כשניים. NGon בדרך כלל מחזיר פחות (ברירת מחדל: 4000). | INT | כן | 200 עד 10000 |
| `mesh_mode` | קבצי glb ו-stl תמיד שומרים משולשים; השתמש ב-fbx או obj כדי לשמור מרובעים ו-n-גונים (ברירת מחדל: `"Quad"`). | COMBO | כן | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ו-stl מגיעים ללא טקסטורות (ברירת מחדל: `"glb"`). | COMBO | כן | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `transfer_texture` | העבר את הטקסטורות של המודל עצמו לרשת ה-low-poly. מודל שנוצר עם material Shaded יוצא שחור; השתמש ב-source Rodin task עבורו (ברירת מחדל: True). | BOOLEAN | כן | False<br>True |
| `resolution` | גודל הטקסטורה: 2K עבור Basic, 4K עבור High (ברירת מחדל: `"Basic"`). | COMBO | כן | `"Basic"`<br>`"High"` |

**הערה:** אפשרות images מקבלת לכל היותר 5 תמונות; תמונה ב-batch נספרת פעם אחת לכל פריים. הפרומפט הטקסטואלי חייב להיות באורך 1 עד 1024 תווים. `uhd_texture` הוא קלט מתקדם.

## פלטים

| שם פלט | תיאור | סוג נתונים |
|-------------|-------------|-----------|
| `model_file` | מודל ה-3D מסוג low-poly שנוצר, בפורמט הקובץ שנבחר. | FILE3DANY |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_PolyGen/he.md)

---
**Source fingerprint (SHA-256):** `0b1e11a35fc2ba7cb390d9280c362ad54b2761ae4e51cab782544e76a7c1e9f0`
