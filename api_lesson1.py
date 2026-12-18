import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=35.18&longitude=136.91&current=temperature_2m"
res = requests.get(url)
print(res.status_code)
data = res.json()
print(data["current"]["temperature_2m"])