import requests

base_url = "https://jsonplaceholder.typicode.com/"
endpoint = "posts"
url = base_url + endpoint
payload = {
    "name": "David",
    "job": "Developer"
}

response = requests.post(url,data=payload)

if response.status_code == 201:
    print("Request is successful and status code is 200", response.json())
else:
    print("Request is not successful")
