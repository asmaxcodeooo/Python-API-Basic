import requests

url = "https://jsonplaceholder.typicode.com/posts/5"
response = requests.get(url)

print("Status Code:", response.status_code)
print("Response Data:")
print(response.json())
