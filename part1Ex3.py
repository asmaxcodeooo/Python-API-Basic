import requests

url = "https://jsonplaceholder.typicode.com/posts/999"
response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Response Data:")
    print(response.json())
else:
    print("Post not found")
