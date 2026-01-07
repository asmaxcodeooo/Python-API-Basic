import requests

def get_weather_by_city():
    print("\n=== Weather Lookup ===")
    
    city = input("Enter city name: ").strip()
    
    # Nominatim API
    geo_url = "https://nominatim.openstreetmap.org/search"
    geo_params = {
        "q": city,
        "format": "json",
        "limit": 1
    }
    headers = {"User-Agent": "PythonWeatherApp/1.0"}  # mandatory for Nominatim
    
    geo_response = requests.get(geo_url, params=geo_params, headers=headers)
    
    if geo_response.status_code != 200 or len(geo_response.json()) == 0:
        print(f"City '{city}' not found!")
        return
    
    geo_data = geo_response.json()[0]
    latitude = geo_data["lat"]
    longitude = geo_data["lon"]
    
    # Open-Meteo API
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }
    
    weather_response = requests.get(weather_url, params=weather_params)
    
    if weather_response.status_code == 200:
        weather = weather_response.json()["current_weather"]
        print(f"\nWeather in {city.title()}:")
        print("Temperature:", weather["temperature"], "°C")
        print("Wind Speed:", weather["windspeed"], "km/h")
    else:
        print("Unable to fetch weather data")

if __name__ == "__main__":
    get_weather_by_city()
