
import requests
import json

url = "https://api.agify.io?name=Yahya"
response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.json()
print(data)

with open("data.json", "w") as f:
    json.dump(data, f)


    