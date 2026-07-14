import requests

base_url = "https://jsonplaceholder.typicode.com/"
endpoint = "posts/1"
url = base_url + endpoint

response = requests.get(url)

if response.status_code == 200:
    print("Request is successful and status code is 200", response.json())
else:
    print("Request is not successful")
