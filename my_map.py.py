import folium

def create_israel_map():
    # 1. הגדרת הקואורדינטות של מרכז ישראל (בערך אזור ירושלים/מרכז)
    center_lat, center_lon = 31.5, 35.0

    # 2. יצירת המפה
    # tiles='CartoDB positron' -> נותן עיצוב נקי, מודרני ובהיר (טוב להדגשת נתונים)
    # zoom_start=8 -> זום שמתאים לראות את כל המדינה
    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=8,
        tiles='CartoDB positron' 
    )

    # 3. (אופציונלי) הוספת סמנים לדוגמה לערים מרכזיות
    cities = [
        {"name": "Jerusalem", "coords": [31.7683, 35.2137], "color": "blue"},
        {"name": "Tel Aviv", "coords": [32.0853, 34.7818], "color": "green"},
        {"name": "Haifa", "coords": [32.7940, 34.9896], "color": "red"},
        {"name": "Eilat", "coords": [29.5577, 34.9519], "color": "orange"}
    ]

    for city in cities:
        folium.Marker(
            location=city["coords"],
            popup=city["name"],
            tooltip=city["name"], # מופיע במעבר עכבר
            icon=folium.Icon(color=city["color"], icon="info-sign")
        ).add_to(m)

    # 4. שמירת המפה לקובץ HTML
    output_file = "israel_beautiful_map.html"
    m.save(output_file)
    print(f"המפה נוצרה בהצלחה! פתח את הקובץ {output_file} בדפדפן שלך.")

if __name__ == "__main__":
    create_israel_map()