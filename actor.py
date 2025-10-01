# actor.py
import requests

API_KEY = "a764bd10bb74ae7a091f31ad3e583c73"  # put your real key here

def get_weather(city: str) -> str:
    """
    Fetches current weather from OpenWeatherMap API.
    """
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        resp = requests.get(url).json()

        if resp.get("cod") != 200:
            return "Weather info not found."

        temp = resp["main"]["temp"]
        desc = resp["weather"][0]["description"]
        return f"{temp}°C, {desc}"
    except Exception as e:
        return f"Error fetching weather: {e}"
