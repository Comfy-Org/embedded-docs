# Meshy: עריכת מודל

הצומת Meshy: Edit Model משנה את צורתו של מודל Meshy ללא טקסטורה על סמך הנחיה בת משפט אחד, באמצעות ה-API של Meshy. התוצאה היא קובץ GLB חדש, ללא טקסטורה וברמת פוליגונים גבוהה (high-poly), שאותו יכול הצומת Texture Model להלביש בטקסטורה כפי שהוא.

## קלטים

| פרמטר | תיאור | סוג נתונים | נדרש | טווח |
|-----------|-------------|-----------|----------|-------|
| `meshy_task_id` | מזהה משימה (task id) של מודל Meshy ללא טקסטורה: Text to Model, Image or Multi-Image to Model עם טקסטורה כבויה, או עריכה קודמת. מודלים עם טקסטורה, Smart Topology ומודלים low-poly נדחים. יש לחבר את זה או את `model_3d`. | MESHY_TASK_ID, STRING | לא | N/A |
| `model_3d` | קובץ GLB ללא טקסטורה ואטום (watertight) לעריכה במקום מזהה משימה; Meshy דוחה קבצים עם טקסטורה וקבצים עם חורים. יש לחבר את זה או את `meshy_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | לא | N/A |
| `reference_images` | עד 5 תמונות המציגות כיצד השינוי אמור להיראות. חריץ מתרחב (Growable slot): חברו תמונות אל `image_1` עד `image_5`. | AUTOGROW | לא | עד 5 תמונות |
| `פרומפט` | משפט אחד המתאר שינוי צורה: הוספה, הסרה, הגדלה או עיצוב מחדש של חלק. המודל כולו עלול להשתנות. לצבע או לחומר יש להשתמש ב-Texture Model. | STRING | כן | 1 עד 600 תווים |
| `seed` | אינו נשלח ל-Meshy. יש לשנות אותו כדי להריץ שוב את העריכה עם אותם קלטים (ברירת מחדל: 42). | INT | כן | 0 עד 2147483647 |

**הערה:** יש לחבר בדיוק אחד מבין `meshy_task_id` ו-`model_3d`. `model_3d` מקבל רק קבצי GLB. ניתן לשלוח את תמונות העזר באצווה; סך כל הפריימים נספר במסגרת המגבלה של 5.

## פלטים

| שם פלט | תיאור | סוג נתונים |
|-------------|-------------|-----------|
| `meshy_task_id` | מזהה המשימה של המודל הנערך, עבור צמתי Meshy מאוחרים יותר. | MESHY_TASK_ID, STRING |
| `GLB` | קובץ GLB ללא טקסטורה וברמת פוליגונים גבוהה (high-poly). הצומת Texture Model מקבל אותו כפי שהוא; הוא חורג ממגבלת ה-rigging, ולכן Rig Model דוחה אותו. | FILE3DGLB |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyEditModelNode/he.md)

---
**Source fingerprint (SHA-256):** `abcdf95c0dfbfed13bad5b789db900b01efe46cbc0118b25ce3e09179f3c8abf`
