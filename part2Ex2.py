import requests

url = "https://jsonplaceholder.typicode.com/users/10"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print("Resource not found")
