# import os
# from dotenv import load_dotenv

# load_dotenv()

# # WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
# # WEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
# API_KEY = os.getenv("https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric")
# # print("API_KEY =", API_KEY)
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"