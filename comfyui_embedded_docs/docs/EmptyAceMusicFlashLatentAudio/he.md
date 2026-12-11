# Empty ACE Music Flash Latent Audio

יוצר latent אודיו ריק עבור מודל ACE Music v1 Flash, בגודל המתאים למספר השניות המבוקש. חברו אותו במקום שבו מצופה latent כדי שה-sampler וה-decoder יעבדו על קנבס שתואם את אורך המוזיקה שמיוצר על ידי ACE Music Flash Generate Music.

## קלטים

| פרמטר | תיאור | סוג נתונים | חובה | טווח |
|-----------|-------------|-----------|----------|-------|
| `seconds` | אורך ה-latent של האודיו בשניות (ברירת מחדל: 30). | FLOAT | כן | 0.04 עד 600 (צעד 0.04) |
| `batch_size` | מספר דגימות ה-latent באצווה (ברירת מחדל: 1). | INT | כן | 1 עד 4096 |

## פלטים

| שם פלט | תיאור | סוג נתונים |
|-------------|-------------|-----------|
| `LATENT` | ה-latent האודיו הריק, עם 128 ערוצים ופריים אחד לכל 1/25 שנייה של אודיו. | LATENT |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/he.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
