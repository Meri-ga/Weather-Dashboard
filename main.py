from weather_api import get_weather
def main():

    city_name = input("Enter The City Name:")
    weather_info = get_weather(city_name)

    temperature = weather_info["main"]["temp"]
    humidity = weather_info["main"]["humidity"]
    wind_speed = weather_info["wind"]["speed"]
    description = weather_info["weather"][0]["description"]
    print(f"Weather Information for {city_name} is :")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")
    print(f"Description: {description}")

main()