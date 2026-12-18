import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 35.18,
    "longitude": 136.91,
    "current": "temperature_2m,relative_humidity_2m",
}
res = requests.get(url, params=params)
data = res.json()
print(data["current"])
print(data["current"]["relative_humidity_2m"])