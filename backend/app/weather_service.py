# import requests
# from app.config import API_KEY

# def fetch_weather(city: str):
#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
#     response = requests.get(url)

#     if response.status_code != 200:
#         raise Exception("City not found or weather API error")

#     data = response.json()

#     return {
#         "city": data["name"],
#         "temperature": data["main"]["temp"],
#         "humidity": data["main"]["humidity"],
#         "wind_speed": data["wind"]["speed"],
#         "description": data["weather"][0]["description"]
#     }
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
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
        "description": data["weather"][0]["description"]
        
    }