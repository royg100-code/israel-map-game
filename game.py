import folium
from folium import plugins
import math

def create_map_game():
    # 1. רשימת היישובים והמיקום האמיתי שלהם (ניתן להוסיף עוד)
    # הפורמט הוא: 'שם': [קו_רוחב, קו_אורך]
    cities = {
        "אילת": [29.5577, 34.9519],
        "ירושלים": [31.7683, 35.2137],
        "תל אביב": [32.0853, 34.7818],
        "חיפה": [32.7940, 34.9896],
        "טבריה": [32.7944, 35.5312],
        "באר שבע": [31.2518, 34.7913],
        "חרמון": [33.3128, 35.7877]
    }

    # 2. יצירת המפה הבסיסית
    m = folium.Map(
        location=[31.5, 34.5], # מרכז המפה
        zoom_start=8,
        tiles='CartoDB positron' # מפה נקייה ובהירה
    )

    # 3. הוספת הסמנים (ה"כרטיסיות") בים
    # אנחנו שומרים את המידע האמיתי בתוך הסמן כדי שה-JavaScript יוכל לבדוק אותו אח"כ
    
    start_lat = 32.0 # מתחילים בים מול תל אביב
    start_lon = 33.0 # עמוק בים
    
    # נבנה סקריפט JS שיכיל את התשובות הנכונות
    correct_answers_js = "var correctAnswers = {};\n"
    
    for i, (city_name, coords) in enumerate(cities.items()):
        # מפזרים אותם בים בטור
        current_start_lat = start_lat + (i * 0.3) 
        
        # יצירת הסמן
        marker = folium.Marker(
            location=[current_start_lat, start_lon], # מתחיל בים
            draggable=True, # מאפשר גרירה
            title=city_name, # מופיע במעבר עכבר
            icon=folium.Icon(color='red', icon='question-sign')
        )
        
        # הוספת פופ-אפ עם שם העיר (שיהיה פתוח תמיד או בלחיצה)
        folium.Popup(city_name, show=True).add_to(marker)
        
        # אנחנו נותנים לכל מרקר ID כדי שנוכל לזהות אותו בקוד הבדיקה
        # (טריק קטן ב-Folium כדי להזריק ID ל-HTML)
        marker.add_child(folium.Element(f'<div id="marker_{i}" class="game-marker" data-city="{city_name}"></div>'))
        
        marker.add_to(m)
        
        # הוספת המיקום הנכון למשתנה JS
        correct_answers_js += f'correctAnswers["{city_name}"] = {{lat: {coords[0]}, lng: {coords[1]}}};\n'

    # 4. הזרקת כפתור ולוגיקת בדיקה (JavaScript)
    # זה החלק שבודק את המרחק ונותן ניקוד
    
    script = f"""
    <script>
    {correct_answers_js}

    function calculateScore() {{
        var totalScore = 0;
        var maxScore = Object.keys(correctAnswers).length * 100;
        var report = "תוצאות המשחק:\\n----------------\\n";
        
        // עוברים על כל המרקרים במפה (בשימוש ה-API של Leaflet)
        map.eachLayer(function(layer) {{
            if (layer instanceof L.Marker) {{
                // משיגים את הטקסט של הפופאפ (שם העיר)
                var cityName = layer.getPopup().getContent();
                
                // מנקים תגיות HTML אם יש
                var tempDiv = document.createElement("div");
                tempDiv.innerHTML = cityName;
                cityName = tempDiv.textContent || tempDiv.innerText || "";

                if (correctAnswers[cityName]) {{
                    var realLoc = L.latLng(correctAnswers[cityName].lat, correctAnswers[cityName].lng);
                    var currentLoc = layer.getLatLng();
                    
                    // חישוב מרחק בקילומטרים
                    var dist = realLoc.distanceTo(currentLoc) / 1000;
                    
                    var points = 0;
                    if (dist < 10) points = 100;       // בול פגיעה (עד 10 ק"מ)
                    else if (dist < 30) points = 70;   // קרוב
                    else if (dist < 60) points = 30;   // בכיוון
                    else points = 0;                   // רחוק מאוד
                    
                    totalScore += points;
                    report += cityName + ": מרחק " + dist.toFixed(1) + " ק\\"מ (" + points + " נק')\\n";
                }}
            }}
        }});
        
        alert(report + "\\nסה\\"כ ניקוד: " + totalScore + " מתוך " + maxScore);
    }}
    </script>
    
    <div style="position: fixed; 
                top: 20px; right: 20px; 
                z-index: 9999; 
                background-color: white; 
                padding: 10px; 
                border: 2px solid black; 
                border-radius: 5px;
                font-family: Arial;">
        <button onclick="calculateScore()" style="font-size: 16px; font-weight: bold; cursor: pointer;">
            🏆 בדוק תוצאה
        </button>
    </div>
    """
    
    # הוספת האלמנט למפה
    m.get_root().html.add_child(folium.Element(script))

    # 5. שמירה
    output_file = "israel_map_game.html"
    m.save(output_file)
    print(f"המשחק נוצר! פתח את {output_file}")

if __name__ == "__main__":
    create_map_game()