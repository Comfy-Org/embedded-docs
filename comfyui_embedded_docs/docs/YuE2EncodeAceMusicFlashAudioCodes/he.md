# YuE2 קידוד קודי שמע של ACE Music Flash

הצומת YuE2 Encode ACE Music Flash Audio Codes מקודד את קודי האודיו שנוצרו על ידי ACE Music Flash Generate Music באמצעות מקודד הטקסט של YuE2. הוא מבצע טוקניזציה לסגנון ולמילים יחד עם קודי האודיו הללו ומחזיר conditioning של YuE2 בתוספת האורך בשניות, אשר מתחבר ל-Empty YuE2 Latent Audio.

## קלטים

| פרמטר | תיאור | סוג נתונים | נדרש | טווח |
|-----------|-------------|-----------|----------|-------|
| `clip` | CLIP מתוך ה-checkpoint של YuE2. | CLIP | כן | N/A |
| `התניה` | Conditioning מתוך ACE Music Flash Generate Music. | CONDITIONING | כן | N/A |
| `סגנון` | תיאור טקסטואלי של הסגנון המוזיקלי. תומך במספר שורות ובפרומפטים דינמיים. | STRING | כן | טקסט רב-שורתי |
| `מילות שיר` | המילים לקידוד. תומך במספר שורות ובפרומפטים דינמיים. | STRING | כן | טקסט רב-שורתי |

**הערה:** קלט ה-conditioning חייב להכיל בדיוק רצף אחד של קודי אודיו מ-ACE Music Flash Generate Music, וה-CLIP חייב להגיע מ-checkpoint של YuE2; אחרת הצומת מעלה שגיאה.

## פלטים

| שם פלט | תיאור | סוג נתונים |
|-------------|-------------|-----------|
| `CONDITIONING` | Conditioning של YuE2 שנבנה מהסגנון, מהמילים ומקודי האודיו של הקלט. | CONDITIONING |
| `שניות` | משך המוזיקה המקודדת בשניות. יש לחבר אותו ל-Empty YuE2 Latent Audio. | FLOAT |

> מסמך זה נוצר על ידי בינה מלאכותית. אם מצאתם שגיאות או שיש לכם הצעות לשיפור, אתם מוזמנים לתרום! [עריכה ב-GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/YuE2EncodeAceMusicFlashAudioCodes/he.md)

---
**Source fingerprint (SHA-256):** `cc0eef8a124e1c62db156bdc9a1434763b034de77e1671e909615aa12d82d8a8`
