import requests

res = requests.get("https://api.github.com/events")
print(res.status_code)
print(res.json())
