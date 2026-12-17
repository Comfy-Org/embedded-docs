# Hi3D: פיצול מודל

חתכו מודל לחלקים הניתנים להדפסה עם Hi3D. כל חלק חוזר כ-mesh נפרד בקובץ GLB אחד, כך שהוא נפתח כערכה (kit) בצופה תלת-ממד או בתוכנת חיתוך (slicer).

## קלטים

### קלטים משותפים

| פרמטר | תיאור | סוג נתונים | חובה | טווח |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | המודל לפיצול. GLB, STL או OBJ, עד 200 MB. | FILE3D | כן | GLB<br>STL<br>OBJ |
| `מצב` | `"character"` מפצל דמות לפי פריסת חלקים, `"general"` מפצל כל מודל לחלקים לפי צורה. בחירת מצב חושפת את הקלטים שלו. | DYNAMIC_COMBO | כן | `"character"`<br>`"general"` |
| `זרע` | זרע השולט אם הצומת ירוץ מחדש; התוצאות אינן דטרמיניסטיות ללא תלות בזרע (ברירת מחדל: 42). | INT | כן | 0 עד 2147483647 |

### קלטים של Character

| פרמטר | תיאור | סוג נתונים | חובה | טווח |
|-----------|-------------|-----------|----------|-------|
| `template` | פריסת החלקים שלפיה נחתכת הדמות (ברירת מחדל: `"6 parts: head, torso, 2 arms, 2 legs"`). | COMBO | כן | `"2 parts: head, body"`<br>`"3 parts: head, torso with arms, legs"`<br>`"4 parts: head, torso with arms, 2 legs"`<br>`"4 parts: head with torso, 2 arms, legs"`<br>`"5 parts: head with torso, 2 arms, 2 legs"`<br>`"6 parts: head, torso, 2 arms, 2 legs"` |
| `joint` | סגנון החיבור בין החלקים (ברירת מחדל: `"ball"`). | COMBO | כן | `"none"`<br>`"ball"`<br>`"dovetail"`<br>`"pin"` |
| `merge_joints` | מחבר את המפרקים לחלקים במקום ליצור אותם כחלקים נפרדים (ברירת מחדל: True). מתעלם כאשר `joint` הוא `"none"`. | BOOLEAN | כן | True או False |

### קלטים של General

| פרמטר | תיאור | סוג נתונים | חובה | טווח |
|-----------|-------------|-----------|----------|-------|
| `detail` | כמה עדין מפוצל המודל (ברירת מחדל: `"medium"`). | COMBO | כן | `"low"`<br>`"medium"`<br>`"high"` |

**הערה:** הקלט חייב להיות GLB, STL או OBJ. הצומת בודק את הפורמט לפני ההעלאה ודוחה פורמטים אחרים.

## פלטים

| שם פלט | תיאור | סוג נתונים |
|-------------|-------------|-----------|
| `GLB` | קובץ GLB אחד שבו כל חלק הוא mesh נפרד. | FILE3DGLB |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DSplitModelNode/he.md)

---
**Source fingerprint (SHA-256):** `d1f50abfffe008c836d4d58146494d8cdd42ba89c130f51b62305032b6851e20`
