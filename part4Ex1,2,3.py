"""
Part 4: Robust Error Handling
=============================
Difficulty: Intermediate+

Learn:
- Try/except blocks for API requests
- Handling network errors
- Timeout handling
- Response validation
- Retry logic
- Logging
"""

import requests
import logging
import time

from requests.exceptions import (
    ConnectionError,
    Timeout,
    HTTPError,
    RequestException
)

# ---------------- LOGGING SETUP ----------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- SAFE API REQUEST ----------------

def safe_api_request(url, timeout=5, retries=3):
    """Make an API request with retry and proper error handling."""

    for attempt in range(1, retries + 1):
        try:
            logging.info(f"Attempt {attempt}: Requesting {url}")
            response = requests.get(url, timeout=timeout)

            response.raise_for_status()
            logging.info("Request successful")

            return {"success": True, "data": response.json()}

        except ConnectionError:
            logging.warning("Connection error occurred")

        except Timeout:
            logging.warning(f"Timeout after {timeout} seconds")

        except HTTPError as e:
            logging.error(f"HTTP Error: {e.response.status_code}")
            return {"success": False, "error": f"HTTP Error: {e.response.status_code}"}

        except RequestException as e:
            logging.error(f"Request failed: {str(e)}")

        if attempt < retries:
            logging.info("Retrying...")
            time.sleep(2)

    return {"success": False, "error": "All retries failed"}

# ---------------- DEMO ERROR HANDLING ----------------

def demo_error_handling():
    """Demonstrate different error scenarios."""
    print("=== Error Handling Demo ===\n")

    # Test 1: Valid URL
    print("--- Test 1: Valid URL ---")
    result = safe_api_request("https://jsonplaceholder.typicode.com/posts/1")
    if result["success"]:
        print(f"Success! Got post: {result['data']['title'][:30]}...")
    else:
        print(f"Failed: {result['error']}")

    # Test 2: 404 Error
    print("\n--- Test 2: 404 Error ---")
    result = safe_api_request("https://jsonplaceholder.typicode.com/posts/99999")
    print(result["error"] if not result["success"] else "Success")

    # Test 3: Invalid Domain
    print("\n--- Test 3: Invalid Domain ---")
    result = safe_api_request("https://this-domain-does-not-exist-12345.com")
    print(result["error"] if not result["success"] else "Success")

    # Test 4: Timeout
    print("\n--- Test 4: Timeout ---")
    result = safe_api_request(
        "https://httpstat.us/200?sleep=5000",
        timeout=1
    )
    print(result["error"] if not result["success"] else "Success")

# ---------------- VALIDATE CRYPTO RESPONSE ----------------

def validate_crypto_response(data):
    """Validate crypto API response structure."""

    if not isinstance(data, dict):
        return False, "Invalid data format"

    if "quotes" not in data:
        return False, "Missing 'quotes' key"

    if "USD" not in data["quotes"]:
        return False, "Missing 'USD' key"

    required_fields = ["price", "percent_change_24h"]
    missing = [f for f in required_fields if f not in data["quotes"]["USD"]]

    if missing:
        return False, f"Missing fields: {missing}"

    return True, None

# ---------------- SAFE CRYPTO FETCH ----------------

def fetch_crypto_safely():
    """Fetch crypto data with retry, validation and logging."""

    print("\n=== Safe Crypto Price Checker ===\n")
    coin = input("Enter coin (btc-bitcoin, eth-ethereum): ").strip().lower()

    if not coin:
        print("Error: Coin name required")
        return

    url = f"https://api.coinpaprika.com/v1/tickers/{coin}"
    result = safe_api_request(url)

    if not result["success"]:
        print(f"Error: {result['error']}")
        return

    is_valid, error = validate_crypto_response(result["data"])
    if not is_valid:
        logging.error(error)
        print(f"Invalid API response: {error}")
        return

    data = result["data"]
    usd = data["quotes"]["USD"]

    print(f"\n{data['name']} ({data['symbol']})")
    print(f"Price: ${usd['price']:,.2f}")
    print(f"24h Change: {usd['percent_change_24h']:+.2f}%")

# ---------------- JSON VALIDATION DEMO ----------------

def validate_json_response():
    """Demonstrate JSON validation."""
    print("\n=== JSON Validation Demo ===\n")

    url = "https://jsonplaceholder.typicode.com/users/1"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        required_fields = ["name", "email", "phone"]
        missing = [f for f in required_fields if f not in data]

        if missing:
            print(f"Missing fields: {missing}")
        else:
            print("All required fields present!")
            print(f"Name: {data['name']}")
            print(f"Email: {data['email']}")
            print(f"Phone: {data['phone']}")

    except requests.exceptions.JSONDecodeError:
        print("Invalid JSON response")

    except Exception as e:
        print(f"Error: {e}")

# ---------------- MAIN ----------------

def main():
    demo_error_handling()
    print("\n" + "=" * 40)
    validate_json_response()
    print("\n" + "=" * 40)
    fetch_crypto_safely()

if __name__ == "__main__":
    main()
