"""
Part 5: Real-World APIs - Weather & Crypto Dashboard
====================================================
Difficulty: Advanced

Exercises Covered:
1. More cities added
2. Compare multiple cryptos
3. POST request example
4. Save results to JSON file
5. API key support (OpenWeatherMap - optional)
"""

import requests
import json
import os
from datetime import datetime

# ---------------- CITIES (Exercise 1) ----------------

CITIES = {
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "bangalore": (12.9716, 77.5946),
    "chennai": (13.0827, 80.2707),
    "kolkata": (22.5726, 88.3639),
    "hyderabad": (17.3850, 78.4867),

    # Added cities ✅
    "pune": (18.5204, 73.8567),
    "jaipur": (26.9124, 75.7873),
    "ahmedabad": (23.0225, 72.5714),
    "new york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "tokyo": (35.6762, 139.6503),
}

# ---------------- CRYPTO IDS ----------------

CRYPTO_IDS = {
    "bitcoin": "btc-bitcoin",
    "ethereum": "eth-ethereum",
    "dogecoin": "doge-dogecoin",
    "cardano": "ada-cardano",
    "solana": "sol-solana",
    "ripple": "xrp-xrp",
}

# ---------------- WEATHER (FREE API) ----------------

def get_weather(city):
    city = city.lower().strip()

    if city not in CITIES:
        print("City not found")
        return None

    lat, lon = CITIES[city]

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "timezone": "auto"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

# ---------------- WEATHER (API KEY SUPPORT - Exercise 5) ----------------

def get_weather_with_api_key(city):
    api_key = os.environ.get("OPENWEATHER_API_KEY")

    if not api_key:
        print("OPENWEATHER_API_KEY not set")
        return None

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

# ---------------- CRYPTO PRICE ----------------

def get_crypto_price(coin):
    coin_id = CRYPTO_IDS.get(coin.lower(), coin)
    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"

    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

# ---------------- EXERCISE 2: COMPARE MULTIPLE CRYPTOS ----------------

def compare_cryptos(coin_list):
    print("\n" + "=" * 55)
    print(" Crypto Price Comparison")
    print("=" * 55)
    print(f"{'Coin':<15}{'Price($)':<15}{'24h Change'}")
    print("-" * 55)

    results = []

    for coin in coin_list:
        try:
            data = get_crypto_price(coin)
            usd = data["quotes"]["USD"]
            print(f"{data['name']:<15}{usd['price']:<15.2f}{usd['percent_change_24h']:+.2f}%")
            results.append(data)
        except Exception:
            print(f"{coin:<15} Error")

    return results

# ---------------- EXERCISE 3: POST REQUEST ----------------

def create_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": "My Post",
        "body": "Content",
        "userId": 1
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()

    print("\nPOST Request Successful!")
    print(response.json())
    return response.json()

# ---------------- EXERCISE 4: SAVE TO JSON FILE ----------------

def save_to_json(data, filename="results.json"):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"\nData saved to {filename}")

# ---------------- DASHBOARD ----------------

def dashboard():
    print("\n" + "=" * 50)
    print(" Real World API Dashboard")
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("1. Weather (Free API)")
        print("2. Compare Cryptos")
        print("3. POST Request Demo")
        print("4. Save Sample Data")
        print("5. Exit")

        choice = input("Select (1-5): ").strip()

        if choice == "1":
            print(f"Available cities: {', '.join(CITIES.keys())}")
            city = input("City: ")
            data = get_weather(city)
            if data:
                print(f"Temperature: {data['current_weather']['temperature']}°C")

        elif choice == "2":
            coins = input("Enter coins (comma separated): ").split(",")
            results = compare_cryptos([c.strip() for c in coins])
            save_to_json(results)

        elif choice == "3":
            post = create_post()
            save_to_json(post, "post.json")

        elif choice == "4":
            sample = {"status": "success", "time": str(datetime.now())}
            save_to_json(sample)

        elif choice == "5":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice")

# ---------------- MAIN ----------------

if __name__ == "__main__":
    dashboard()
