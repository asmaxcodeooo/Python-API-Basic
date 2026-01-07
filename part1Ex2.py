import requests

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

print("Status Code:", response.status_code)
print("Users Data:")
print(response.json())
