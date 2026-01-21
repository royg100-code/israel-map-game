# משחק מפת ישראל 🗺️

משחק אינטראקטיבי שבו צריך למקם ערים על מפת ישראל.

## תכונות

- 🎯 משחק דינמי עם ניקוד אוטומטי
- 🏆 לוח תוצאות
- 🎉 אנימציות כיפיות כשפוגעים בול
- 📊 מעקב ניקוד בזמן אמת
- 🎨 עיצוב מודרני ויפה

## התקנה

1. התקן את התלויות:
```bash
pip install -r requirements.txt
```

2. הרץ את השרת:
```bash
python app.py
```

3. פתח בדפדפן:
```
http://localhost:5000
```

## מבנה הפרויקט

```
test/
├── app.py                    # שרת Flask הראשי
├── database.py               # ניהול מסד נתונים SQLite
├── game.py                   # יצירת מפה (לא בשימוש כרגע)
├── requirements.txt          # תלויות Python
├── templates/
│   ├── index.html            # מסך כניסה
│   ├── game.html             # מסך המשחק
│   └── leaderboard.html      # לוח תוצאות
└── static/                   # קבצי CSS/JS (אם יש)
```

## טכנולוגיות

- **Backend**: Flask (Python)
- **Frontend**: HTML, JavaScript, Leaflet.js
- **Database**: SQLite
- **Maps**: CartoDB (מפה לבנה בלי שמות)

## רישיון

MIT
