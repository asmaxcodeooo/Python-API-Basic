import requests

url = "https://jsonplaceholder.typicode.com/posts/1/comments"
response = requests.get(url)

if response.status_code == 200:
    comments = response.json()
    print("Total number of comments:", len(comments))
else:
    print("Comments not found")
