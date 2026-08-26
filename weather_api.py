import os
from dotenv import load_dotenv
import requests

load_dotenv()

api_key = os.getenv("API_KEY")

 
def get_weather(city_name) : 
    all_parms = {
    "q": city_name,
    "appid": api_key,
    "units": "metric"
}
    try:
        weather_info = requests.get('https://api.openweathermap.org/data/2.5/weather',   
        params = all_parms ).json()
    except requests.exceptions.RequestException:
        print("Oops! There is a problem.")

    return weather_info

