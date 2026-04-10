import requests
from app.config import API_KEY, BASE_URL

def fetch_weather(city: str):
    if not API_KEY:
        raise Exception("API key not found. Check your .env file.")

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()
    except requests.exceptions.Timeout:
        raise Exception("Weather API request timed out")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Request failed: {str(e)}")

    if response.status_code != 200:
        error_message = data.get("message", "Weather API error")
        raise Exception(error_message)

    return {
        "name": data["name"],
        "main": {
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"]
        },
        "weather": [
            {
                "main": data["weather"][0]["main"],
                "description": data["weather"][0]["description"]
            }
        ],
        "wind": {
            "speed": data["wind"]["speed"]
        }
    }