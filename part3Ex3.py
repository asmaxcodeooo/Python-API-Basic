import requests

# -------------------- WEATHER FUNCTION --------------------
def get_weather_by_city():
    print("\n=== Weather Lookup ===")
    
    city = input("Enter city name: ").strip()
    
    # Nominatim API (geocoding)
    geo_url = "https://nominatim.openstreetmap.org/search"
    geo_params = {"q": city, "format": "json", "limit": 1}
    headers = {"User-Agent": "PythonWeatherApp/1.0"}  # Required by Nominatim
    
    try:
        geo_response = requests.get(geo_url, params=geo_params, headers=headers, timeout=5)
        geo_response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("Error connecting to geocoding API:", e)
        return
    
    data = geo_response.json()
    if len(data) == 0:
        print(f"City '{city}' not found!")
        return
    
    latitude = data[0]["lat"]
    longitude = data[0]["lon"]
    
    # Open-Meteo API
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {"latitude": latitude, "longitude": longitude, "current_weather": True}
    
    try:
        weather_response = requests.get(weather_url, params=weather_params, timeout=5)
        weather_response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("Error connecting to weather API:", e)
        return
    
    weather = weather_response.json().get("current_weather")
    if weather:
        print(f"\nWeather in {city.title()}:")
        print("Temperature:", weather["temperature"], "°C")
        print("Wind Speed:", weather["windspeed"], "km/h")
    else:
        print("Weather data not available.")

# -------------------- TODOS BY COMPLETION STATUS --------------------
def search_todos_by_status():
    print("\n=== Todo Search by Completion Status ===")
    
    status = input("Enter completion status (true / false): ").strip().lower()
    if status not in ["true", "false"]:
        print("Invalid status! Please enter 'true' or 'false'.")
        return
    
    url = "https://jsonplaceholder.typicode.com/todos"
    params = {"completed": status}
    
    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("Error connecting to todos API:", e)
        return
    
    todos = response.json()
    print(f"\nTotal Todos Found: {len(todos)}")
    
    for todo in todos[:5]:  # show first 5
        print("-", todo["title"])

# -------------------- TODOS BY USER ID WITH VALIDATION --------------------
def search_todos_by_user():
    print("\n=== Todo Search by User ID ===")
    
    user_input = input("Enter user ID (number): ").strip()
    if not user_input.isdigit():
        print("Invalid input! Please enter a number.")
        return
    
    user_id = int(user_input)
    
    status = input("Enter completion status (true / false, optional): ").strip().lower()
    if status not in ["true", "false", ""]:
        print("Invalid status! Please enter 'true', 'false', or leave empty.")
        return
    
    url = "https://jsonplaceholder.typicode.com/todos"
    params = {"userId": user_id}
    if status:
        params["completed"] = status
    
    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("Error connecting to todos API:", e)
        return
    
    todos = response.json()
    if len(todos) == 0:
        print(f"No todos found for user ID {user_id}.")
        return
    
    print(f"\nTotal Todos Found for User {user_id}: {len(todos)}")
    for todo in todos[:5]:  # show first 5
        print("-", todo["title"])

# -------------------- MAIN MENU --------------------
if __name__ == "__main__":
    while True:
        print("\n=== MENU ===")
        print("1. Get Weather by City")
        print("2. Search Todos by Completion Status")
        print("3. Search Todos by User ID")
        print("4. Exit")
        
        choice = input("Enter choice (1/2/3/4): ").strip()
        
        if choice == "1":
            get_weather_by_city()
        elif choice == "2":
            search_todos_by_status()
        elif choice == "3":
            search_todos_by_user()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please select 1, 2, 3 or 4.")
